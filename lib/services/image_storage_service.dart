import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import '../shared/utils/local_file_helper.dart';
import 'supabase_service.dart';

/// Centralized service for persisting, resolving, and syncing high-resolution
/// botanical specimen photos across local storage, Flutter Web, and Supabase Cloud Storage.
class ImageStorageService {
  final SupabaseService _supabaseService;

  ImageStorageService({SupabaseService? supabaseService})
      : _supabaseService = supabaseService ?? SupabaseService.instance;

  /// Saves a specimen photo to the permanent local documents directory on native platforms,
  /// or returns a persistent base64 data URI (when [imageBytes] is provided) on Flutter Web.
  Future<String> saveLocalSpecimen(
    String sourcePath,
    String discoveryId, {
    Uint8List? imageBytes,
  }) async {
    try {
      if (kIsWeb) {
        if (imageBytes != null && imageBytes.isNotEmpty) {
          // Encode as a persistent data URI so offline/guest Web discoveries survive browser reloads.
          final lower = sourcePath.toLowerCase();
          final mime = lower.endsWith('.png')
              ? 'image/png'
              : lower.endsWith('.webp')
                  ? 'image/webp'
                  : 'image/jpeg';
          return 'data:$mime;base64,${base64Encode(imageBytes)}';
        }
        return sourcePath;
      }

      final cleanSource = sourcePath.startsWith('file://')
          ? sourcePath.replaceFirst('file://', '')
          : sourcePath;
      final ext = sourcePath.contains('.')
          ? sourcePath.split('.').last.split('?').first
          : 'jpg';
      final copiedPath = await copyToAppDocuments(
        sourcePath: cleanSource,
        targetFileName: 'specimen_$discoveryId.$ext',
      );
      return copiedPath ?? sourcePath;
    } catch (e) {
      debugPrint('[Mossy] ImageStorageService.saveLocalSpecimen error: $e');
      return sourcePath;
    }
  }

  /// Synchronizes a specimen photo to Supabase Storage bucket 'discovery-photos'.
  /// Accepts direct [imageBytes] so uploads work seamlessly on Flutter Web as well as Mobile.
  /// Returns public URL if successful, or null if offline/demo.
  Future<String?> uploadSpecimenToCloud({
    required String localPath,
    required String discoveryId,
    required String userId,
    Uint8List? imageBytes,
  }) async {
    try {
      if (_supabaseService.isDemoMode ||
          !_supabaseService.isInitialized ||
          _supabaseService.storage == null ||
          _supabaseService.auth?.currentUser == null) {
        return null;
      }

      Uint8List? bytes = imageBytes;
      if (bytes == null || bytes.isEmpty) {
        if (kIsWeb) return null;
        final cleanPath = localPath.startsWith('file://')
            ? localPath.replaceFirst('file://', '')
            : localPath;
        bytes = await readLocalFileBytes(cleanPath);
      }
      if (bytes == null || bytes.isEmpty) return null;

      final storagePath = '$userId/discovery_$discoveryId.jpg';

      await _supabaseService.storage!
          .from('discovery-photos')
          .uploadBinary(
            storagePath,
            bytes,
            fileOptions: const FileOptions(
              upsert: true,
              contentType: 'image/jpeg',
            ),
          );

      final publicUrl = _supabaseService.storage!
          .from('discovery-photos')
          .getPublicUrl(storagePath);

      if (publicUrl.isNotEmpty) {
        return publicUrl;
      }
    } catch (e) {
      debugPrint('[Mossy] ImageStorageService cloud upload error: $e');
    }
    return null;
  }

  /// Resolves an image path, guaranteeing that local photos remain accessible
  /// even if app container UUID changes upon iOS/Android updates.
  static Future<String> resolveImagePath(String path) async {
    if (kIsWeb ||
        path.isEmpty ||
        path.startsWith('http://') ||
        path.startsWith('https://') ||
        path.startsWith('blob:') ||
        path.startsWith('data:')) {
      return path;
    }
    try {
      final clean =
          path.startsWith('file://') ? path.replaceFirst('file://', '') : path;
      final resolved = await resolveInAppDocuments(clean);
      if (resolved != null) {
        return resolved;
      }
    } catch (e) {
      debugPrint('[Mossy] ImageStorageService.resolveImagePath error: $e');
    }
    return path;
  }

  /// Synchronously normalizes a file path or returns URLs untouched.
  static String resolveImagePathSync(String path) {
    if (path.isEmpty ||
        path.startsWith('http://') ||
        path.startsWith('https://') ||
        path.startsWith('blob:') ||
        path.startsWith('data:')) {
      return path;
    }
    final clean =
        path.startsWith('file://') ? path.replaceFirst('file://', '') : path;
    return clean;
  }

  /// Deletes a local specimen photo from storage when discovery is deleted.
  Future<void> deleteLocalSpecimen(String imagePath) async {
    if (kIsWeb ||
        imagePath.isEmpty ||
        imagePath.startsWith('http://') ||
        imagePath.startsWith('https://') ||
        imagePath.startsWith('blob:') ||
        imagePath.startsWith('data:')) {
      return;
    }
    try {
      final resolved = await resolveImagePath(imagePath);
      await deleteLocalFileIfPresent(resolved);
    } catch (e) {
      debugPrint('[Mossy] ImageStorageService.deleteLocalSpecimen error: $e');
    }
  }
}
