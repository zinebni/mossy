import 'package:cached_network_image/cached_network_image.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';

import '../../core/theme/app_colors.dart';
import '../../services/image_storage_service.dart';
import '../utils/local_file_helper.dart';

/// Cross-platform widget for rendering an [XFile] picked from camera or gallery.
/// Safely avoids `Image.file` on Flutter Web (`kIsWeb`), using `Image.network`
/// for browser `blob:` / `data:` URLs and falling back to `Image.memory`.
class XFileImage extends StatefulWidget {
  final XFile file;
  final BoxFit fit;
  final Widget? errorWidget;

  const XFileImage({
    super.key,
    required this.file,
    this.fit = BoxFit.cover,
    this.errorWidget,
  });

  @override
  State<XFileImage> createState() => _XFileImageState();
}

class _XFileImageState extends State<XFileImage> {
  Future<Uint8List>? _bytesFuture;
  bool _networkFailed = false;

  @override
  void didUpdateWidget(covariant XFileImage oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.file.path != widget.file.path || oldWidget.file != widget.file) {
      _bytesFuture = null;
      _networkFailed = false;
    }
  }

  Widget _buildFallback() {
    return widget.errorWidget ??
        const Center(
          child: Icon(Icons.broken_image_rounded, color: Colors.white54, size: 48),
        );
  }

  Widget _buildMemoryFallback() {
    _bytesFuture ??= widget.file.readAsBytes();
    return FutureBuilder<Uint8List>(
      future: _bytesFuture,
      builder: (context, snapshot) {
        if (snapshot.hasData && snapshot.data!.isNotEmpty) {
          return Image.memory(
            snapshot.data!,
            fit: widget.fit,
            errorBuilder: (_, __, ___) => _buildFallback(),
          );
        }
        if (snapshot.hasError) {
          return _buildFallback();
        }
        return const Center(
          child: SizedBox(
            width: 24,
            height: 24,
            child: CircularProgressIndicator(strokeWidth: 2, color: AppColors.sageGreen),
          ),
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final path = widget.file.path;

    if (kIsWeb) {
      final isWebUrl = path.startsWith('blob:') ||
          path.startsWith('http://') ||
          path.startsWith('https://') ||
          path.startsWith('data:');
      if (isWebUrl && !_networkFailed) {
        return Image.network(
          path,
          fit: widget.fit,
          errorBuilder: (_, __, ___) {
            WidgetsBinding.instance.addPostFrameCallback((_) {
              if (mounted && !_networkFailed) {
                setState(() => _networkFailed = true);
              }
            });
            return _buildFallback();
          },
        );
      }
      return _buildMemoryFallback();
    }

    // Native (iOS / Android / Desktop)
    final localWidget = buildLocalFileImage(
      path,
      fit: widget.fit,
      errorBuilder: (_, __, ___) => _buildFallback(),
    );
    if (localWidget != null) {
      return localWidget;
    }

    return _buildMemoryFallback();
  }
}

/// Cross-platform widget for rendering persisted [Discovery.imagePath] values
/// across Mobile, Desktop, and Flutter Web (supports `https://`, `blob:`,
/// `data:image/...;base64,...`, and native local filesystem paths).
class SpecimenImage extends StatelessWidget {
  final String imagePath;
  final BoxFit fit;
  final int? memCacheWidth;
  final Widget? placeholder;
  final Widget? errorWidget;
  final bool useCachedNetwork;

  const SpecimenImage({
    super.key,
    required this.imagePath,
    this.fit = BoxFit.cover,
    this.memCacheWidth,
    this.placeholder,
    this.errorWidget,
    this.useCachedNetwork = true,
  });

  Widget _defaultPlaceholder() {
    return placeholder ??
        Container(
          color: AppColors.mintLight,
          child: const Center(
            child: SizedBox(
              width: 24,
              height: 24,
              child: CircularProgressIndicator(strokeWidth: 2, color: AppColors.sageGreen),
            ),
          ),
        );
  }

  Widget _defaultFallback() {
    return errorWidget ??
        Container(
          color: AppColors.mintLight,
          child: const Center(
            child: Icon(Icons.eco_rounded, color: AppColors.sageGreen, size: 36),
          ),
        );
  }

  @override
  Widget build(BuildContext context) {
    if (imagePath.isEmpty) {
      return _defaultFallback();
    }

    // 1. Data URI (e.g. persistent local base64 specimen on Flutter Web)
    if (imagePath.startsWith('data:image')) {
      try {
        final uriData = UriData.parse(imagePath);
        final bytes = uriData.contentAsBytes();
        return Image.memory(
          bytes,
          fit: fit,
          cacheWidth: memCacheWidth,
          errorBuilder: (_, __, ___) => _defaultFallback(),
        );
      } catch (_) {
        return _defaultFallback();
      }
    }

    // 2. Browser Object URL (`blob:http://...` on Flutter Web)
    if (imagePath.startsWith('blob:')) {
      if (!kIsWeb) return _defaultFallback();
      return Image.network(
        imagePath,
        fit: fit,
        cacheWidth: memCacheWidth,
        errorBuilder: (_, __, ___) => _defaultFallback(),
      );
    }

    // 3. Remote HTTP / HTTPS URL (Supabase Storage, Unsplash demo URLs, etc.)
    if (imagePath.startsWith('http://') || imagePath.startsWith('https://')) {
      if (!kIsWeb && useCachedNetwork) {
        return CachedNetworkImage(
          imageUrl: imagePath,
          fit: fit,
          memCacheWidth: memCacheWidth,
          placeholder: (_, __) => _defaultPlaceholder(),
          errorWidget: (_, __, ___) => _defaultFallback(),
        );
      }
      return Image.network(
        imagePath,
        fit: fit,
        cacheWidth: memCacheWidth,
        loadingBuilder: (context, child, loadingProgress) {
          if (loadingProgress == null) return child;
          return _defaultPlaceholder();
        },
        errorBuilder: (_, __, ___) => _defaultFallback(),
      );
    }

    // 4. Local filesystem path (Mobile / Desktop only — never called on Web)
    if (kIsWeb) {
      return _defaultFallback();
    }

    final cleanPath = ImageStorageService.resolveImagePathSync(imagePath);
    final localImage = buildLocalFileImage(
      cleanPath,
      fit: fit,
      cacheWidth: memCacheWidth,
      errorBuilder: (_, __, ___) => _defaultFallback(),
    );
    return localImage ?? _defaultFallback();
  }
}
