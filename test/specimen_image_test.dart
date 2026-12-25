import 'dart:convert';
import 'dart:typed_data';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:image_picker/image_picker.dart';

import 'package:mossy/services/image_storage_service.dart';
import 'package:mossy/services/plant_identification_service.dart';
import 'package:mossy/shared/widgets/specimen_image.dart';

// Valid 1x1 transparent PNG bytes
final Uint8List _kTransparentPng = base64Decode(
  'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=',
);

void main() {
  group('Cross-platform SpecimenImage & XFileImage', () {
    testWidgets('XFileImage renders in-memory XFile without using Image.file when no local file exists',
        (tester) async {
      final xFile = XFile.fromData(
        _kTransparentPng,
        name: 'leaf.png',
        mimeType: 'image/png',
      );

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: SizedBox(
              width: 120,
              height: 120,
              child: XFileImage(file: xFile),
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();

      expect(find.byType(Image), findsOneWidget);
      expect(tester.takeException(), isNull);
    });

    testWidgets('SpecimenImage renders data:image base64 URI cleanly', (tester) async {
      final dataUri = 'data:image/png;base64,${base64Encode(_kTransparentPng)}';

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: SizedBox(
              width: 120,
              height: 120,
              child: SpecimenImage(imagePath: dataUri),
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();

      expect(find.byType(Image), findsOneWidget);
      expect(tester.takeException(), isNull);
    });

    testWidgets('SpecimenImage renders fallback cleanly for empty or missing paths', (tester) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: Scaffold(
            body: SizedBox(
              width: 120,
              height: 120,
              child: SpecimenImage(imagePath: ''),
            ),
          ),
        ),
      );
      await tester.pump();

      expect(find.byIcon(Icons.eco_rounded), findsOneWidget);
      expect(tester.takeException(), isNull);
    });

    test('ImageStorageService preserves blob: and data: URIs untouched', () async {
      const blobUrl = 'blob:http://localhost:54321/abc-123';
      const dataUrl = 'data:image/jpeg;base64,/9j/4AAQSkZJRg==';

      expect(await ImageStorageService.resolveImagePath(blobUrl), blobUrl);
      expect(await ImageStorageService.resolveImagePath(dataUrl), dataUrl);
      expect(ImageStorageService.resolveImagePathSync(blobUrl), blobUrl);
      expect(ImageStorageService.resolveImagePathSync(dataUrl), dataUrl);
    });

    test('PlantNetIdentificationService.ensureSupportedFormat preserves JPEG and PNG headers', () async {
      final jpegHeader = Uint8List.fromList([0xFF, 0xD8, 0xFF, 0xE0, 0x00, 0x10]);
      final (_, jpgName, jpgMime) =
          await PlantNetIdentificationService.ensureSupportedFormat(jpegHeader, 'photo.webp');
      expect(jpgName, 'specimen.jpg');
      expect(jpgMime, 'image/jpeg');

      final (_, pngName, pngMime) =
          await PlantNetIdentificationService.ensureSupportedFormat(_kTransparentPng, 'unnamed');
      expect(pngName, 'specimen.png');
      expect(pngMime, 'image/png');
    });
  });
}
