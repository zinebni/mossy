import 'dart:io';
import 'dart:typed_data';
import 'package:flutter/widgets.dart';
import 'package:path_provider/path_provider.dart';

/// Native (`dart:io`) implementation for iOS, Android, macOS, Windows, and Linux.
bool localFileExistsSync(String path) {
  if (path.isEmpty) return false;
  try {
    return File(path).existsSync();
  } catch (_) {
    return false;
  }
}

Future<bool> localFileExists(String path) async {
  if (path.isEmpty) return false;
  try {
    return await File(path).exists();
  } catch (_) {
    return false;
  }
}

Future<Uint8List?> readLocalFileBytes(String path) async {
  if (path.isEmpty) return null;
  try {
    final file = File(path);
    if (!await file.exists()) return null;
    return await file.readAsBytes();
  } catch (_) {
    return null;
  }
}

Future<String?> copyToAppDocuments({
  required String sourcePath,
  required String targetFileName,
}) async {
  final file = File(sourcePath);
  if (!await file.exists()) return null;
  final docsDir = await getApplicationDocumentsDirectory();
  final targetPath = '${docsDir.path}/$targetFileName';
  await file.copy(targetPath);
  return targetPath;
}

Future<String?> resolveInAppDocuments(String cleanPath) async {
  final file = File(cleanPath);
  if (await file.exists()) {
    return file.path;
  }
  final filename = cleanPath.split(RegExp(r'[/\\]')).last;
  final docsDir = await getApplicationDocumentsDirectory();
  final candidate = File('${docsDir.path}/$filename');
  if (await candidate.exists()) {
    return candidate.path;
  }
  return null;
}

Future<void> deleteLocalFileIfPresent(String resolvedPath) async {
  final file = File(resolvedPath);
  if (await file.exists()) {
    await file.delete();
  }
}

Widget? buildLocalFileImage(
  String path, {
  BoxFit fit = BoxFit.cover,
  int? cacheWidth,
  Widget Function(BuildContext, Object, StackTrace?)? errorBuilder,
}) {
  final file = File(path);
  if (!file.existsSync()) return null;
  return Image.file(
    file,
    fit: fit,
    cacheWidth: cacheWidth,
    errorBuilder: errorBuilder,
  );
}
