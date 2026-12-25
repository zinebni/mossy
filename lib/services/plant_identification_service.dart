import 'dart:async';
import 'dart:convert';
import 'dart:math';
import 'dart:ui' as ui;
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import '../shared/models/identification_result.dart';
import '../shared/models/plant_candidate.dart';

/// Abstract interface for plant identification providers.
abstract class PlantIdentificationService {
  Future<IdentificationResult> identifyPlant(
    Uint8List imageBytes,
    String fileName, {
    String language = 'en',
  });
}

// ============================================================================
// REAL PLANTNET API IMPLEMENTATION (WITH TRANSCODING, RETRY & GEMINI FALLBACK)
// ============================================================================

/// Production implementation that calls the Pl@ntNet REST API directly,
/// automatically transcoding unsupported image formats (WebP, HEIC, BMP, GIF)
/// to PNG, retrying transient network/DNS drops, and falling back to
/// [GeminiVisionPlantIdentificationService] when browser CORS or server errors
/// block Pl@ntNet (e.g. on Flutter Web localhost).
class PlantNetIdentificationService implements PlantIdentificationService {
  final String apiKey;
  final String geminiApiKey;

  static const String _baseUrl = 'https://my-api.plantnet.org/v2/identify/all';
  static const int _maxCandidates = 5;
  static const Duration _perAttemptTimeout = Duration(seconds: 14);

  PlantNetIdentificationService(
    this.apiKey, {
    this.geminiApiKey = '',
  });

  static bool _isJpeg(Uint8List bytes) =>
      bytes.length >= 3 &&
      bytes[0] == 0xFF &&
      bytes[1] == 0xD8 &&
      bytes[2] == 0xFF;

  static bool _isPng(Uint8List bytes) =>
      bytes.length >= 8 &&
      bytes[0] == 0x89 &&
      bytes[1] == 0x50 &&
      bytes[2] == 0x4E &&
      bytes[3] == 0x47;

  /// Pl@ntNet v2 strictly accepts JPEG or PNG buffers (`HTTP 400` otherwise).
  /// Converts WebP, HEIC, BMP, or GIF images to valid PNG bytes in memory.
  static Future<(Uint8List, String, String)> ensureSupportedFormat(
    Uint8List bytes,
    String fileName,
  ) async {
    if (_isJpeg(bytes)) {
      return (bytes, 'specimen.jpg', 'image/jpeg');
    }
    if (_isPng(bytes)) {
      return (bytes, 'specimen.png', 'image/png');
    }

    try {
      final codec = await ui.instantiateImageCodec(bytes);
      final frame = await codec.getNextFrame();
      final byteData = await frame.image.toByteData(format: ui.ImageByteFormat.png);
      frame.image.dispose();
      codec.dispose();
      if (byteData != null && byteData.lengthInBytes > 0) {
        final pngBytes = byteData.buffer.asUint8List(
          byteData.offsetInBytes,
          byteData.lengthInBytes,
        );
        debugPrint(
          '[PlantNet] Transcoded unsupported image format (${bytes.length}B) -> PNG (${pngBytes.length}B)',
        );
        return (pngBytes, 'specimen.png', 'image/png');
      }
    } catch (e) {
      debugPrint('[PlantNet] Could not transcode image buffer: $e');
    }

    final safeName = fileName.isNotEmpty && fileName.contains('.')
        ? fileName
        : 'specimen.jpg';
    return (bytes, safeName, 'image/jpeg');
  }

  @override
  Future<IdentificationResult> identifyPlant(
    Uint8List imageBytes,
    String fileName, {
    String language = 'en',
  }) async {
    if (apiKey.isEmpty) {
      if (geminiApiKey.isNotEmpty) {
        return await GeminiVisionPlantIdentificationService(geminiApiKey)
            .identifyPlant(imageBytes, fileName, language: language);
      }
      debugPrint('[PlantNet] No API key — falling back to demo service.');
      return await DemoPlantIdentificationService().identifyPlant(
        imageBytes,
        fileName,
        language: language,
      );
    }

    final (normalizedBytes, normalizedName, mimeType) =
        await ensureSupportedFormat(imageBytes, fileName);

    final langCode = language.startsWith('fr') ? 'fr' : 'en';
    final uri = Uri.parse(
      '$_baseUrl?api-key=$apiKey&nb-results=$_maxCandidates&lang=$langCode',
    );

    // On Web, fail over immediately on CORS error; on Native, retry transient DNS/TCP drops.
    final int maxAttempts = kIsWeb ? 1 : 2;
    Map<String, dynamic>? lastErrorPayload;

    for (int attempt = 1; attempt <= maxAttempts; attempt++) {
      try {
        final request = http.MultipartRequest('POST', uri);
        request.files.add(
          http.MultipartFile.fromBytes(
            'images',
            normalizedBytes,
            filename: normalizedName,
          ),
        );
        request.fields['organs'] = 'auto';

        debugPrint(
          '[PlantNet] Attempt $attempt/$maxAttempts: sending ${normalizedBytes.length} bytes ($mimeType)...',
        );

        final streamedResponse =
            await request.send().timeout(_perAttemptTimeout);
        final response = await http.Response.fromStream(streamedResponse);

        debugPrint('[PlantNet] Response status: ${response.statusCode}');

        if (response.statusCode == 200) {
          return _parseSuccessResponse(response.body);
        } else if (response.statusCode == 404) {
          // 404 from PlantNet means the image was analyzed and no plant species matched
          return const IdentificationResult(
            status: IdentificationStatus.notFound,
            candidates: [],
            bestMatch: null,
            rawResponse: {'error': 'no_match', 'status': 404},
          );
        } else {
          debugPrint(
            '[PlantNet] API error ${response.statusCode}: ${response.body}',
          );
          lastErrorPayload = {
            'error': 'api_error',
            'status': response.statusCode,
            'body': response.body,
          };
          // Retry only on transient server/rate errors (408, 429, 5xx)
          final retryable = response.statusCode == 408 ||
              response.statusCode == 429 ||
              response.statusCode >= 500;
          if (!retryable || attempt == maxAttempts) {
            break;
          }
        }
      } catch (e) {
        debugPrint('[PlantNet] Attempt $attempt exception: $e');
        lastErrorPayload = {'error': e.toString()};
        if (attempt == maxAttempts) {
          break;
        }
      }

      // Brief backoff before retry on transient network/DNS drop
      await Future.delayed(const Duration(milliseconds: 700));
    }

    // If Pl@ntNet could not be reached or blocked by browser CORS (403 / ClientException),
    // seamlessly fall back to Gemini multimodal botanical identification if configured.
    if (geminiApiKey.isNotEmpty) {
      debugPrint(
        '[PlantNet] Falling back to Gemini Vision botanical identification...',
      );
      final fallbackResult =
          await GeminiVisionPlantIdentificationService(geminiApiKey)
              .identifyPlant(
        normalizedBytes,
        normalizedName,
        language: language,
        mimeTypeOverride: mimeType,
      );
      if (fallbackResult.status != IdentificationStatus.error) {
        return fallbackResult;
      }
    }

    return IdentificationResult(
      status: IdentificationStatus.error,
      candidates: const [],
      bestMatch: null,
      rawResponse: lastErrorPayload ?? const {'error': 'unknown_error'},
    );
  }

  IdentificationResult _parseSuccessResponse(String body) {
    try {
      final json = jsonDecode(body) as Map<String, dynamic>;
      final resultsRaw = json['results'] as List<dynamic>? ?? [];

      final candidates = resultsRaw.map((raw) {
        final r = raw as Map<String, dynamic>;
        final species = r['species'] as Map<String, dynamic>? ?? {};
        final family = species['family'] as Map<String, dynamic>? ?? {};
        final commonNames = species['commonNames'] as List<dynamic>? ?? [];

        final scientificName =
            species['scientificNameWithoutAuthor'] as String? ??
                species['scientificName'] as String? ??
                'Unknown';
        final commonName = commonNames.isNotEmpty
            ? commonNames.first.toString()
            : scientificName;
        final familyName =
            family['scientificNameWithoutAuthor'] as String? ?? '';
        final score = (r['score'] as num?)?.toDouble() ?? 0.0;

        // Extract image URL from PlantNet result if available
        final images = r['images'] as List<dynamic>? ?? [];
        String? imageUrl;
        if (images.isNotEmpty && images.first is Map<String, dynamic>) {
          final firstImage = images.first as Map<String, dynamic>;
          final url2m = firstImage['url'];
          if (url2m is Map<String, dynamic>) {
            imageUrl = url2m['m'] as String? ?? url2m['o'] as String?;
          }
        }

        return PlantCandidate(
          scientificName: scientificName,
          commonName: commonName,
          family: familyName,
          score: score,
          imageUrl: imageUrl,
        );
      }).toList();

      candidates.sort((a, b) => b.score.compareTo(a.score));

      if (candidates.isEmpty) {
        return IdentificationResult(
          status: IdentificationStatus.notFound,
          candidates: const [],
          bestMatch: null,
          rawResponse: json,
        );
      }

      final best = candidates.first;
      // Keep low-score botanical matches as uncertain rather than discarding them
      if (best.score < 0.08) {
        return IdentificationResult(
          status: IdentificationStatus.notFound,
          candidates: const [],
          bestMatch: null,
          rawResponse: json,
        );
      }

      final status = best.score >= 0.75
          ? IdentificationStatus.identified
          : IdentificationStatus.uncertain;

      return IdentificationResult(
        status: status,
        candidates: candidates,
        bestMatch: best,
        rawResponse: json,
      );
    } catch (e) {
      debugPrint('[PlantNet] Failed to parse response: $e');
      return IdentificationResult(
        status: IdentificationStatus.error,
        candidates: const [],
        bestMatch: null,
        rawResponse: {'parse_error': e.toString()},
      );
    }
  }
}

// ============================================================================
// GEMINI VISION MULTIMODAL FALLBACK (CORS-SAFE ON WEB + NETWORK BACKUP)
// ============================================================================

/// Identifies plant species using Google Gemini multimodal vision.
/// Supports direct browser CORS on Flutter Web and handles WebP/JPEG/PNG natively.
class GeminiVisionPlantIdentificationService
    implements PlantIdentificationService {
  final String apiKey;

  static const List<String> _visionModels = [
    'gemini-3.5-flash-lite',
    'gemini-flash-lite-latest',
  ];
  static const Duration _timeout = Duration(seconds: 15);

  GeminiVisionPlantIdentificationService(this.apiKey);

  @override
  Future<IdentificationResult> identifyPlant(
    Uint8List imageBytes,
    String fileName, {
    String language = 'en',
    String? mimeTypeOverride,
  }) async {
    if (apiKey.isEmpty) {
      return const IdentificationResult(
        status: IdentificationStatus.error,
        candidates: [],
        bestMatch: null,
      );
    }

    final isFrench = language.startsWith('fr');
    final ext = fileName.split('.').last.toLowerCase();
    final mimeType = mimeTypeOverride ??
        (ext == 'png'
            ? 'image/png'
            : ext == 'webp'
                ? 'image/webp'
                : 'image/jpeg');

    final prompt = '''
You are an expert botanist classifying a user photograph.
1. Determine if this image clearly shows a real plant, flower, leaf, tree, moss, fern, cactus, or botanical specimen.
2. If there is NO plant in the photo (e.g. only a person, animal, blank wall, furniture, car, screen without plant), set "isPlant": false and "candidates": [].
3. If there IS a plant, set "isPlant": true and return up to 3 ranked botanical species candidates, with "commonName" written in ${isFrench ? 'FRENCH' : 'ENGLISH'}, "scientificName" without author citation (binomial name only, e.g. "Bellis perennis"), botanical "family" (e.g. "Asteraceae"), and confidence "score" between 0.0 and 1.0.

Return ONLY valid JSON matching this schema:
{
  "isPlant": true,
  "candidates": [
    {
      "scientificName": "Bellis perennis",
      "commonName": "${isFrench ? 'Pâquerette' : 'Common Daisy'}",
      "family": "Asteraceae",
      "score": 0.92
    }
  ]
}
''';

    final base64Image = base64Encode(imageBytes);
    Map<String, dynamic>? lastError;

    for (final model in _visionModels) {
      try {
        final url =
            'https://generativelanguage.googleapis.com/v1beta/models/$model:generateContent?key=$apiKey';

        final response = await http
            .post(
              Uri.parse(url),
              headers: const {'Content-Type': 'application/json'},
              body: jsonEncode({
                'contents': [
                  {
                    'parts': [
                      {
                        'inline_data': {
                          'mime_type': mimeType,
                          'data': base64Image,
                        },
                      },
                      {'text': prompt},
                    ],
                  },
                ],
                'generationConfig': {
                  'temperature': 0.1,
                  'maxOutputTokens': 500,
                  'responseMimeType': 'application/json',
                },
              }),
            )
            .timeout(_timeout);

        if (response.statusCode == 200) {
          return _parseGeminiVisionResponse(response.body);
        } else {
          debugPrint(
            '[GeminiVision] Model $model returned ${response.statusCode}',
          );
          lastError = {
            'status': response.statusCode,
            'body': response.body,
          };
        }
      } catch (e) {
        debugPrint('[GeminiVision] Exception with $model: $e');
        lastError = {'error': e.toString()};
      }
    }

    return IdentificationResult(
      status: IdentificationStatus.error,
      candidates: const [],
      bestMatch: null,
      rawResponse: lastError,
    );
  }

  IdentificationResult _parseGeminiVisionResponse(String body) {
    try {
      final outer = jsonDecode(body) as Map<String, dynamic>;
      final outerCandidates = outer['candidates'] as List<dynamic>? ?? [];
      if (outerCandidates.isEmpty) {
        return const IdentificationResult(
          status: IdentificationStatus.error,
          candidates: [],
          bestMatch: null,
        );
      }

      final content =
          outerCandidates.first['content'] as Map<String, dynamic>? ?? {};
      final parts = content['parts'] as List<dynamic>? ?? [];
      if (parts.isEmpty) {
        return const IdentificationResult(
          status: IdentificationStatus.error,
          candidates: [],
          bestMatch: null,
        );
      }

      String rawText = (parts.first['text'] as String? ?? '').trim();
      if (rawText.startsWith('```')) {
        rawText = rawText
            .replaceFirst(RegExp(r'^```(?:json)?\s*'), '')
            .replaceFirst(RegExp(r'\s*```$'), '');
      }

      final parsed = jsonDecode(rawText) as Map<String, dynamic>;
      final isPlant = parsed['isPlant'] as bool? ?? false;
      final rawList = parsed['candidates'] as List<dynamic>? ?? [];

      if (!isPlant || rawList.isEmpty) {
        return IdentificationResult(
          status: IdentificationStatus.notFound,
          candidates: const [],
          bestMatch: null,
          rawResponse: parsed,
        );
      }

      final candidates = rawList
          .whereType<Map<String, dynamic>>()
          .map((item) {
            final sci =
                (item['scientificName'] as String? ?? '').trim();
            final common =
                (item['commonName'] as String? ?? sci).trim();
            final fam = (item['family'] as String? ?? '').trim();
            final score =
                ((item['score'] as num?)?.toDouble() ?? 0.85).clamp(0.0, 1.0);
            return PlantCandidate(
              scientificName: sci.isNotEmpty ? sci : 'Unknown',
              commonName: common.isNotEmpty ? common : sci,
              family: fam,
              score: score,
            );
          })
          .where((c) => c.scientificName != 'Unknown')
          .toList();

      if (candidates.isEmpty) {
        return IdentificationResult(
          status: IdentificationStatus.notFound,
          candidates: const [],
          bestMatch: null,
          rawResponse: parsed,
        );
      }

      candidates.sort((a, b) => b.score.compareTo(a.score));
      final best = candidates.first;

      return IdentificationResult(
        status: best.score >= 0.7
            ? IdentificationStatus.identified
            : IdentificationStatus.uncertain,
        candidates: candidates,
        bestMatch: best,
        rawResponse: {'provider': 'gemini_vision', ...parsed},
      );
    } catch (e) {
      debugPrint('[GeminiVision] Parse error: $e');
      return IdentificationResult(
        status: IdentificationStatus.error,
        candidates: const [],
        bestMatch: null,
        rawResponse: {'parse_error': e.toString()},
      );
    }
  }
}

// ============================================================================
// DEMO FALLBACK IMPLEMENTATION (used when no API key is present)
// ============================================================================

/// Offline demo implementation with curated botanical candidate pools.
/// Used as a fallback when no Pl@ntNet API key is configured.
class DemoPlantIdentificationService implements PlantIdentificationService {
  final Random _random = Random();

  static const List<List<PlantCandidate>> _candidatePools = [
    [
      PlantCandidate(
        scientificName: 'Bellis perennis',
        commonName: 'Common Daisy',
        family: 'Asteraceae',
        score: 0.94,
        imageUrl: 'https://images.unsplash.com/photo-1560717789-0ac7c58ac90a?auto=format&fit=crop&w=800&q=80',
      ),
      PlantCandidate(
        scientificName: 'Leucanthemum vulgare',
        commonName: 'Oxeye Daisy',
        family: 'Asteraceae',
        score: 0.73,
        imageUrl: 'https://images.unsplash.com/photo-1597848212624-a19eb35e2651?auto=format&fit=crop&w=800&q=80',
      ),
      PlantCandidate(
        scientificName: 'Tripleurospermum inodorum',
        commonName: 'Scentless Chamomile',
        family: 'Asteraceae',
        score: 0.49,
      ),
      PlantCandidate(
        scientificName: 'Erigeron annuus',
        commonName: 'Daisy Fleabane',
        family: 'Asteraceae',
        score: 0.32,
      ),
    ],
    [
      PlantCandidate(
        scientificName: 'Taraxacum officinale',
        commonName: 'Common Dandelion',
        family: 'Asteraceae',
        score: 0.91,
        imageUrl: 'https://images.unsplash.com/photo-1518895949257-7621c3c786d7?auto=format&fit=crop&w=800&q=80',
      ),
      PlantCandidate(
        scientificName: 'Sonchus oleraceus',
        commonName: 'Common Sowthistle',
        family: 'Asteraceae',
        score: 0.67,
      ),
      PlantCandidate(
        scientificName: 'Hieracium pilosella',
        commonName: 'Mouse-ear Hawkweed',
        family: 'Asteraceae',
        score: 0.44,
      ),
      PlantCandidate(
        scientificName: 'Hypochaeris radicata',
        commonName: "Cat's Ear",
        family: 'Asteraceae',
        score: 0.28,
      ),
    ],
    [
      PlantCandidate(
        scientificName: 'Rosa canina',
        commonName: 'Dog Rose',
        family: 'Rosaceae',
        score: 0.89,
        imageUrl: 'https://images.unsplash.com/photo-1559563458-527698bf5295?auto=format&fit=crop&w=800&q=80',
      ),
      PlantCandidate(
        scientificName: 'Rosa rubiginosa',
        commonName: 'Sweet Briar',
        family: 'Rosaceae',
        score: 0.65,
      ),
      PlantCandidate(
        scientificName: 'Rubus fruticosus',
        commonName: 'Wild Blackberry',
        family: 'Rosaceae',
        score: 0.42,
      ),
    ],
    [
      PlantCandidate(
        scientificName: 'Lavandula angustifolia',
        commonName: 'English Lavender',
        family: 'Lamiaceae',
        score: 0.96,
        imageUrl: 'https://images.unsplash.com/photo-1528183429752-a97d0bf99b5a?auto=format&fit=crop&w=800&q=80',
      ),
      PlantCandidate(
        scientificName: 'Lavandula stoechas',
        commonName: 'French Lavender',
        family: 'Lamiaceae',
        score: 0.71,
      ),
      PlantCandidate(
        scientificName: 'Salvia officinalis',
        commonName: 'Common Sage',
        family: 'Lamiaceae',
        score: 0.48,
      ),
    ],
    [
      PlantCandidate(
        scientificName: 'Trifolium repens',
        commonName: 'White Clover',
        family: 'Fabaceae',
        score: 0.93,
        imageUrl: 'https://images.unsplash.com/photo-1589307004396-1c20163359d9?auto=format&fit=crop&w=800&q=80',
      ),
      PlantCandidate(
        scientificName: 'Trifolium pratense',
        commonName: 'Red Clover',
        family: 'Fabaceae',
        score: 0.68,
      ),
      PlantCandidate(
        scientificName: 'Medicago lupulina',
        commonName: 'Black Medick',
        family: 'Fabaceae',
        score: 0.43,
      ),
    ],
    [
      PlantCandidate(
        scientificName: 'Hedera helix',
        commonName: 'Common Ivy',
        family: 'Araliaceae',
        score: 0.90,
        imageUrl: 'https://images.unsplash.com/photo-1518531933037-91b2f5f229cc?auto=format&fit=crop&w=800&q=80',
      ),
      PlantCandidate(
        scientificName: 'Hedera hibernica',
        commonName: 'Atlantic Ivy',
        family: 'Araliaceae',
        score: 0.72,
      ),
      PlantCandidate(
        scientificName: 'Parthenocissus tricuspidata',
        commonName: 'Boston Ivy',
        family: 'Vitaceae',
        score: 0.38,
      ),
    ],
  ];

  static const Map<String, String> _frenchCommonNames = {
    'bellis perennis': 'Pâquerette',
    'leucanthemum vulgare': 'Marguerite commune',
    'tripleurospermum inodorum': 'Camomille inodore',
    'erigeron annuus': 'Vergerette annuelle',
    'taraxacum officinale': 'Pissenlit commun',
    'sonchus oleraceus': 'Laiteron maraîcher',
    'hieracium pilosella': 'Piloselle',
    'hypochaeris radicata': 'Porcelle enracinée',
    'rosa canina': 'Églantier commun',
    'rosa rubiginosa': 'Églantier odorant',
    'rubus fruticosus': 'Ronce commune',
    'lavandula angustifolia': 'Lavande vraie',
    'lavandula stoechas': 'Lavande papillon',
    'salvia officinalis': 'Sauge officinale',
    'trifolium repens': 'Trèfle blanc',
    'trifolium pratense': 'Trèfle des prés',
    'medicago lupulina': 'Minette',
    'hedera helix': 'Lierre grimpant',
    'hedera hibernica': 'Lierre d\'Irlande',
    'parthenocissus tricuspidata': 'Vigne vierge',
  };

  @override
  Future<IdentificationResult> identifyPlant(
    Uint8List imageBytes,
    String fileName, {
    String language = 'en',
  }) async {
    await Future.delayed(const Duration(milliseconds: 1400));

    final poolIndex = imageBytes.isNotEmpty
        ? (imageBytes.length % _candidatePools.length)
        : _random.nextInt(_candidatePools.length);

    final selectedPool = _candidatePools[poolIndex];
    final isFrench = language.startsWith('fr');

    final localizedCandidates = selectedPool.map((c) {
      final frenchName = isFrench ? _frenchCommonNames[c.scientificName.toLowerCase()] : null;
      return PlantCandidate(
        scientificName: c.scientificName,
        commonName: frenchName ?? c.commonName,
        family: c.family,
        score: c.score,
        imageUrl: c.imageUrl,
      );
    }).toList();

    final bestMatch = localizedCandidates.first;

    return IdentificationResult(
      status: bestMatch.score > 0.75
          ? IdentificationStatus.identified
          : IdentificationStatus.uncertain,
      candidates: localizedCandidates,
      bestMatch: bestMatch,
      rawResponse: {
        'provider': 'mossy_demo_engine',
        'matched_pool': poolIndex,
        'image_size': imageBytes.length,
        'filename': fileName,
        'language': language,
      },
    );
  }
}
