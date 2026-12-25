import 'dart:typed_data';
import 'package:flutter/widgets.dart';

/// Stub implementation used on Flutter Web where `dart:io` filesystem operations
/// and `Image.file` are unsupported.
bool localFileExistsSync(String path) => false;

Future<bool> localFileExists(String path) async => false;

Future<Uint8List?> readLocalFileBytes(String path) async => null;

Future<String?> copyToAppDocuments({
  required String sourcePath,
  required String targetFileName,
}) async =>
    null;

Future<String?> resolveInAppDocuments(String path) async => null;

Future<void> deleteLocalFileIfPresent(String path) async {}

Widget? buildLocalFileImage(
  String path, {
  BoxFit fit = BoxFit.cover,
  int? cacheWidth,
  Widget Function(BuildContext, Object, StackTrace?)? errorBuilder,
}) =>
    null;
