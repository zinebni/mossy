import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../../services/achievement_service.dart';
import '../../services/ai_content_service.dart';
import '../../services/camera_service.dart';
import '../../services/discovery_service.dart';
import '../../services/garden_service.dart';
import '../../services/image_storage_service.dart';
import '../../services/location_service.dart';
import '../../services/mission_service.dart';
import '../../services/plant_identification_service.dart';
import '../../services/points_service.dart';
import '../../services/quest_service.dart';
import '../../services/sound_service.dart';
import '../../services/supabase_service.dart';

import '../models/achievement.dart';
import '../models/discovery.dart';
import '../models/garden_state.dart';
import '../models/user_mission.dart';
import '../models/user_profile.dart';
import 'auth_provider.dart';

// ============================================================================
// 1. CORE CONFIGURATION & SERVICE PROVIDERS
// ============================================================================

/// Tracks whether demo mode is actively enabled.
final demoModeProvider = StateProvider<bool>((ref) {
  return SupabaseService.instance.isDemoMode;
});

/// Shared SupabaseService instance provider.
final supabaseServiceProvider = Provider<SupabaseService>((ref) {
  return SupabaseService.instance;
});

/// Provider for plant identification service.
/// Uses real Pl@ntNet API (with Gemini Vision backup for Web CORS / network drops)
/// when API keys are set, otherwise falls back to offline demo.
final plantIdentificationServiceProvider = Provider<PlantIdentificationService>((ref) {
  final plantNetKey = (dotenv.env['PLANTNET_API_KEY'] ?? '').trim();
  final geminiKey = (dotenv.env['GEMINI_API_KEY'] ?? '').trim();
  if (plantNetKey.isNotEmpty) {
    return PlantNetIdentificationService(
      plantNetKey,
      geminiApiKey: geminiKey,
    );
  }
  if (geminiKey.isNotEmpty) {
    return GeminiVisionPlantIdentificationService(geminiKey);
  }
  return DemoPlantIdentificationService();
});

/// Provider for AI educational content generation.
/// Uses real Gemini API when GEMINI_API_KEY is set, otherwise falls back to demo.
final aiContentServiceProvider = Provider<AiContentService>((ref) {
  final geminiKey = dotenv.env['GEMINI_API_KEY'] ?? '';
  if (geminiKey.isNotEmpty) {
    return GeminiAiContentService(geminiKey);
  }
  return DemoAiContentService();
});

/// Provider for discovery management.
final discoveryServiceProvider = Provider<DiscoveryService>((ref) {
  final isDemo = ref.watch(demoModeProvider);
  final supabase = ref.watch(supabaseServiceProvider);
  return isDemo
      ? DemoDiscoveryService()
      : SupabaseDiscoveryService(supabase);
});

/// Provider for nature missions and quests.
final missionServiceProvider = Provider<MissionService>((ref) {
  final isDemo = ref.watch(demoModeProvider);
  final supabase = ref.watch(supabaseServiceProvider);
  return isDemo
      ? DemoMissionService()
      : SupabaseMissionService(supabase);
});

/// Provider for achievements milestones.
final achievementServiceProvider = Provider<AchievementService>((ref) {
  final isDemo = ref.watch(demoModeProvider);
  final supabase = ref.watch(supabaseServiceProvider);
  return isDemo
      ? DemoAchievementService()
      : SupabaseAchievementService(supabase);
});

/// Provider for virtual garden state management.
final gardenServiceProvider = Provider<GardenService>((ref) {
  final isDemo = ref.watch(demoModeProvider);
  final supabase = ref.watch(supabaseServiceProvider);
  return isDemo
      ? DemoGardenService()
      : SupabaseGardenService(supabase);
});

/// Provider for sound effects service.
final soundServiceProvider = Provider<SoundService>((ref) => SoundService.instance);

/// Notifier for cozy background music mute/enabled state.
class BackgroundMusicNotifier extends StateNotifier<bool> {
  final SoundService _soundService;

  BackgroundMusicNotifier(this._soundService) : super(!_soundService.isMusicMuted) {
    _loadState();
  }

  Future<void> _loadState() async {
    await _soundService.initPreferences();
    if (mounted) state = !_soundService.isMusicMuted;
  }

  Future<void> toggle() async {
    await _soundService.toggleMusic();
    if (mounted) state = !_soundService.isMusicMuted;
  }

  Future<void> setEnabled(bool enabled) async {
    await _soundService.setMusicMuted(!enabled);
    if (mounted) state = enabled;
  }
}

/// Global provider for background music state.
final backgroundMusicProvider =
    StateNotifierProvider<BackgroundMusicNotifier, bool>((ref) {
  final sound = ref.watch(soundServiceProvider);
  return BackgroundMusicNotifier(sound);
});

/// Notifier for sound effects mute/enabled state.
class SoundEffectsNotifier extends StateNotifier<bool> {
  final SoundService _soundService;

  SoundEffectsNotifier(this._soundService) : super(!_soundService.isMuted) {
    _loadState();
  }

  Future<void> _loadState() async {
    await _soundService.initPreferences();
    if (mounted) state = !_soundService.isMuted;
  }

  Future<void> toggle() async {
    await _soundService.toggleSound();
    if (mounted) state = !_soundService.isMuted;
  }

  Future<void> setEnabled(bool enabled) async {
    await _soundService.setSoundMuted(!enabled);
    if (mounted) state = enabled;
  }
}

/// Global provider for sound effects state.
final soundEffectsProvider =
    StateNotifierProvider<SoundEffectsNotifier, bool>((ref) {
  final sound = ref.watch(soundServiceProvider);
  return SoundEffectsNotifier(sound);
});

/// Provider for points reward tracking.
final pointsServiceProvider = Provider<PointsService>((ref) {
  final isDemo = ref.watch(demoModeProvider);
  final supabase = ref.watch(supabaseServiceProvider);
  return isDemo
      ? DemoPointsService()
      : SupabasePointsService(supabase);
});

/// Provider for camera and image selection service.
final cameraServiceProvider = Provider<CameraService>((ref) {
  return CameraService();
});

/// Provider for optional geolocation service.
final locationServiceProvider = Provider<LocationService>((ref) {
  return LocationService();
});

/// Provider for botanical specimen photo persistence and cloud storage.
final imageStorageServiceProvider = Provider<ImageStorageService>((ref) {
  final supabase = ref.watch(supabaseServiceProvider);
  return ImageStorageService(supabaseService: supabase);
});

/// Provider for local-first Adventure Quests engine.
final questServiceProvider = Provider<QuestService>((ref) {
  return LocalQuestService();
});

// ============================================================================
// 2. STATE NOTIFIERS AND DATA PROVIDERS
// ============================================================================

/// Notifier managing the list of user botanical discoveries.
class DiscoveriesNotifier extends StateNotifier<AsyncValue<List<Discovery>>> {
  final DiscoveryService _service;
  final String _userId;
  final Ref _ref;

  DiscoveriesNotifier(this._service, this._userId, this._ref)
      : super(const AsyncValue.loading()) {
    if (_userId.isEmpty) {
      state = const AsyncValue.data([]);
    } else {
      loadDiscoveries();
    }
  }

  Future<void> loadDiscoveries() async {
    if (_userId.isEmpty) {
      state = const AsyncValue.data([]);
      return;
    }
    try {
      final discoveries = await _service.getDiscoveries(userId: _userId);
      state = AsyncValue.data(discoveries);
      try {
        _ref.read(userProfileProvider.notifier).reconcileWithDiscoveriesAndGarden();
      } catch (_) {}
    } catch (e, st) {
      state = AsyncValue.error(e, st);
    }
  }

  /// Finds an existing discovery matching the species name for the current user.
  Discovery? findExisting(String scientificName, {String commonName = ''}) {
    final list = state.value ?? [];
    final key = Discovery.makeSpeciesKey(scientificName: scientificName, commonName: commonName);
    if (key.isEmpty) return null;
    for (final d in list) {
      if (d.userId == _userId && d.speciesKey == key) {
        return d;
      }
    }
    return null;
  }

  Future<void> addDiscovery(Discovery discovery) async {
    final previousState = state;
    try {
      final currentList = state.value ?? [];
      final key = discovery.speciesKey;
      final existingIndex = currentList.indexWhere(
        (d) => d.userId == discovery.userId &&
            (d.id == discovery.id || (key.isNotEmpty && d.speciesKey == key)),
      );

      final saved = await _service.saveDiscovery(discovery);
      if (!mounted) return;

      List<Discovery> updatedList;
      if (existingIndex >= 0) {
        updatedList = List.of(currentList);
        updatedList[existingIndex] = saved;
        state = AsyncValue.data(updatedList);
        return; // Safe save: duplicate detection does not award duplicate quest or milestone XP!
      } else {
        updatedList = [saved, ...currentList.where((d) => d.id != saved.id)];
        state = AsyncValue.data(updatedList);
      }

      // Quest integration — non-critical: a failure must not break the save.
      try {
        await _ref.read(questsProvider.notifier).onDiscoverySaved(saved);
      } catch (e) {
        debugPrint('[Mossy] Quest update skipped (non-critical): $e');
      }

      // Check achievement milestones immediately on discovery save
      if (mounted) {
        try {
          final distinctFamilies = updatedList
              .map((d) => d.family.trim().toLowerCase())
              .where((f) => f.isNotEmpty)
              .toSet()
              .length;
          await _ref.read(achievementsProvider.notifier).checkProgression(
            discoveryCount: updatedList.length,
            distinctFamilyCount: distinctFamilies,
          );
        } catch (e) {
          debugPrint('[Mossy] Achievement check on save error: $e');
        }
      }
    } catch (e) {
      if (mounted) state = previousState;
      debugPrint('[Mossy] Failed to save discovery: $e');
      rethrow;
    }
  }

  Future<void> updateDiscovery(Discovery discovery) async {
    final previousState = state;
    try {
      final updated = await _service.updateDiscovery(discovery);
      state = state.whenData((list) =>
          list.map((d) => d.id == updated.id ? updated : d).toList());
    } catch (e) {
      state = previousState;
      debugPrint('[Mossy] Failed to update discovery: $e');
      rethrow;
    }
  }

  Future<void> deleteDiscovery(String id) async {
    final previousState = state;
    try {
      state = state.whenData((list) => list.where((d) => d.id != id).toList());
      await _service.deleteDiscovery(id);
    } catch (e) {
      state = previousState;
      debugPrint('[Mossy] Failed to delete discovery: $e');
      rethrow;
    }
  }

  Future<void> toggleFavorite(String id) async {
    try {
      final updated = await _service.toggleFavorite(id);
      state = state.whenData((list) =>
          list.map((d) => d.id == updated.id ? updated : d).toList());
    } catch (e) {
      debugPrint('[Mossy] Failed to toggle favorite: $e');
    }
  }
}

/// Global provider for user discoveries.
final discoveriesProvider =
    StateNotifierProvider<DiscoveriesNotifier, AsyncValue<List<Discovery>>>((ref) {
  final service = ref.watch(discoveryServiceProvider);
  final auth = ref.watch(authProvider);
  final userId = auth.user?.id ?? '';
  return DiscoveriesNotifier(service, userId, ref);
});

/// Notifier managing active, in-progress, and completed user challenges.
class MissionsNotifier extends StateNotifier<AsyncValue<List<UserMission>>> {
  final MissionService _service;
  final String _userId;
  final Ref? _ref;

  MissionsNotifier(this._service, this._userId, [this._ref])
      : super(const AsyncValue.loading()) {
    if (_userId.isEmpty) {
      state = const AsyncValue.data([]);
    } else {
      loadMissions();
    }
  }

  Future<void> loadMissions() async {
    if (_userId.isEmpty) {
      if (mounted) state = const AsyncValue.data([]);
      return;
    }
    try {
      final missions = await _service.getUserMissions(_userId);
      if (mounted) state = AsyncValue.data(missions);
    } catch (e, st) {
      if (mounted) state = AsyncValue.error(e, st);
    }
  }

  Future<UserMission> startMission(String missionId) async {
    final updated = await _service.startMission(_userId, missionId);
    state = state.whenData((list) {
      final exists = list.any((um) => um.id == updated.id);
      if (exists) {
        return list.map((um) => um.id == updated.id ? updated : um).toList();
      }
      return [...list, updated];
    });
    return updated;
  }

  Future<UserMission> completeMission(
    String userMissionId, {
    Map<String, dynamic>? verificationData,
  }) async {
    final updated = await _service.completeMission(
      userMissionId,
      verificationData: verificationData,
    );
    state = state.whenData((list) =>
        list.map((um) => um.id == updated.id ? updated : um).toList());

    if (_ref != null) {
      try {
        await _ref.read(achievementsProvider.notifier).checkProgression();
      } catch (_) {}
    }
    return updated;
  }

  Future<List<UserMission>> checkDiscoveryAgainstMissions(Discovery discovery) async {
    final currentList = state.value ?? [];
    final newlyCompleted = <UserMission>[];

    for (final um in currentList) {
      if (um.isCompleted) continue;
      final completed = await _service.verifyMissionWithDiscovery(
        _userId,
        um.missionId,
        discovery,
      );
      if (completed != null) {
        newlyCompleted.add(completed);
      }
    }

    if (newlyCompleted.isNotEmpty) {
      await loadMissions();
      if (_ref != null) {
        try {
          await _ref.read(achievementsProvider.notifier).checkProgression();
        } catch (_) {}
      }
    }
    return newlyCompleted;
  }
}

/// Global provider for missions and adventures.
final missionsProvider =
    StateNotifierProvider<MissionsNotifier, AsyncValue<List<UserMission>>>((ref) {
  final service = ref.watch(missionServiceProvider);
  final auth = ref.watch(authProvider);
  final userId = auth.user?.id ?? '';
  return MissionsNotifier(service, userId, ref);
});

/// Notifier managing achievement tracking, progression evaluation, and unlocks.
class AchievementsNotifier extends StateNotifier<AsyncValue<List<Achievement>>> {
  final AchievementService _service;
  final String _userId;
  final Ref? _ref;

  AchievementsNotifier(this._service, this._userId, [this._ref])
      : super(const AsyncValue.loading()) {
    loadAchievements();
  }

  Future<void> loadAchievements() async {
    try {
      final list = await _service.getAchievements(_userId);
      if (mounted) state = AsyncValue.data(list);
    } catch (e, st) {
      if (mounted) state = AsyncValue.error(e, st);
    }
  }

  Future<List<Achievement>> checkProgression({
    int? discoveryCount,
    int? distinctFamilyCount,
    int? completedMissionsCount,
    int? gardenLevel,
  }) async {
    int effectiveDiscoveries = discoveryCount ?? 0;
    int effectiveFamilies = distinctFamilyCount ?? 0;
    int effectiveMissions = completedMissionsCount ?? 0;
    int effectiveGardenLevel = gardenLevel ?? 1;

    if (_ref != null) {
      try {
        if (discoveryCount == null || distinctFamilyCount == null) {
          final discoveries = _ref.read(discoveriesProvider).value ?? [];
          effectiveDiscoveries = discoveryCount ?? discoveries.length;
          effectiveFamilies = distinctFamilyCount ??
              discoveries
                  .map((d) => d.family.trim().toLowerCase())
                  .where((f) => f.isNotEmpty)
                  .toSet()
                  .length;
        }

        if (completedMissionsCount == null) {
          final missions = _ref.read(missionsProvider).value ?? [];
          final completedMissions = missions.where((m) => m.isCompleted).length;
          final quests = _ref.read(questsProvider).value ?? [];
          final completedQuests = quests.where((q) => q.isCompleted).length;
          effectiveMissions = completedMissions + completedQuests;
        }

        if (gardenLevel == null) {
          final garden = _ref.read(gardenStateProvider).value;
          final profile = _ref.read(userProfileProvider).value ?? _ref.read(authProvider).user;
          final totalPoints = profile?.totalPoints ?? 0;
          effectiveGardenLevel = garden?.gardenLevel ?? GardenState.calculateLevel(totalPoints);
        }
      } catch (e) {
        debugPrint('[Mossy] Notice inspecting providers for achievements: $e');
      }
    }

    return checkAndAward(
      discoveryCount: effectiveDiscoveries,
      distinctFamilyCount: effectiveFamilies,
      completedMissionsCount: effectiveMissions,
      gardenLevel: effectiveGardenLevel,
    );
  }

  Future<List<Achievement>> checkAndAward({
    int? discoveryCount,
    int? distinctFamilyCount,
    int? completedMissionsCount,
    int? gardenLevel,
  }) async {
    final newlyUnlocked = await _service.checkAndAwardAchievements(
      _userId,
      discoveryCount: discoveryCount,
      distinctFamilyCount: distinctFamilyCount,
      completedMissionsCount: completedMissionsCount,
      gardenLevel: gardenLevel,
    );

    if (!mounted) return newlyUnlocked;

    if (newlyUnlocked.isNotEmpty) {
      if (_ref != null) {
        try {
          _ref.read(latestBadgeAwardProvider.notifier).state = newlyUnlocked.first;
        } catch (_) {}
      }
      final list = await _service.getAchievements(_userId);
      if (mounted) state = AsyncValue.data(list);
    }
    return newlyUnlocked;
  }

  Future<Achievement?> unlock(String achievementId) async {
    final unlocked = await _service.unlockAchievement(_userId, achievementId);
    if (!mounted) return unlocked;
    if (unlocked != null) {
      if (_ref != null) {
        try {
          _ref.read(latestBadgeAwardProvider.notifier).state = unlocked;
        } catch (_) {}
      }
      final list = await _service.getAchievements(_userId);
      if (mounted) state = AsyncValue.data(list);
    }
    return unlocked;
  }
}

/// Tracks the most recently awarded achievement badge for celebration alerts.
final latestBadgeAwardProvider = StateProvider<Achievement?>((ref) => null);

/// Global provider for achievements.
final achievementsProvider =
    StateNotifierProvider<AchievementsNotifier, AsyncValue<List<Achievement>>>((ref) {
  final service = ref.watch(achievementServiceProvider);
  final auth = ref.watch(authProvider);
  final userId = auth.user?.id ?? '';
  return AchievementsNotifier(service, userId, ref);
});

/// Notifier managing virtual garden state.
class GardenStateNotifier extends StateNotifier<AsyncValue<GardenState>> {
  final GardenService _service;
  final String _userId;
  final int _userPoints;

  GardenStateNotifier(this._service, this._userId, [this._userPoints = 0])
      : super(AsyncValue.data(GardenState(
          userId: _userId,
          gardenLevel: _userPoints > 0 ? GardenState.calculateLevel(_userPoints) : 1,
          totalPoints: _userPoints,
          unlockedItems: GardenState.defaultUnlockedItemsForLevel(
            _userPoints > 0 ? GardenState.calculateLevel(_userPoints) : 1,
          ),
          updatedAt: DateTime.now(),
        ))) {
    if (_userId.isNotEmpty) {
      loadGardenState();
    }
  }

  Future<void> loadGardenState([int? pointsOverride]) async {
    if (_userId.isEmpty) {
      final pts = pointsOverride ?? _userPoints;
      final lvl = pts > 0 ? GardenState.calculateLevel(pts) : 1;
      if (mounted) {
        state = AsyncValue.data(GardenState(
          userId: '',
          gardenLevel: lvl,
          totalPoints: pts,
          unlockedItems: GardenState.defaultUnlockedItemsForLevel(lvl),
          updatedAt: DateTime.now(),
        ));
      }
      return;
    }
    try {
      var garden = await _service.getGardenState(_userId);
      final pts = pointsOverride ?? _userPoints;
      if (pts > 0) {
        final ptsLevel = GardenState.calculateLevel(pts);
        if (ptsLevel > garden.gardenLevel) {
          garden = await _service.updateGardenLevel(_userId, ptsLevel);
        }
        if (garden.totalPoints != pts) {
          garden = garden.copyWith(totalPoints: pts);
        }
      }
      if (mounted) state = AsyncValue.data(garden);
    } catch (e, st) {
      if (mounted) state = AsyncValue.error(e, st);
    }
  }

  Future<GardenState> updateLevel(int newLevel) async {
    final updated = await _service.updateGardenLevel(_userId, newLevel);
    if (mounted) state = AsyncValue.data(updated);
    return updated;
  }

  Future<GardenState> unlockItem(String itemId) async {
    final updated = await _service.unlockGardenItem(_userId, itemId);
    if (mounted) state = AsyncValue.data(updated);
    return updated;
  }

  Future<GardenState> checkProgression(int totalPoints) async {
    final updated = await _service.checkProgression(_userId, totalPoints);
    final synced = updated.copyWith(totalPoints: totalPoints);
    if (mounted) state = AsyncValue.data(synced);
    return synced;
  }

  Future<GardenState> syncWithPoints(int totalPoints) async {
    if (!mounted) return await _service.checkProgression(_userId, totalPoints);
    return checkProgression(totalPoints);
  }
}

/// Global provider for garden state.
final gardenStateProvider =
    StateNotifierProvider<GardenStateNotifier, AsyncValue<GardenState>>((ref) {
  final service = ref.watch(gardenServiceProvider);
  final auth = ref.watch(authProvider);
  final userId = auth.user?.id ?? '';
  final points = auth.user?.totalPoints ?? 0;
  return GardenStateNotifier(service, userId, points);
});

/// Notifier managing user profile state and points advancement.
class UserProfileNotifier extends StateNotifier<AsyncValue<UserProfile>> {
  final PointsService _pointsService;
  final Ref _ref;
  final UserProfile? _authUser;

  UserProfileNotifier(this._pointsService, this._ref, [this._authUser])
      : super(_authUser != null ? AsyncValue.data(_authUser) : const AsyncValue.loading()) {
    if (_authUser != null) {
      loadProfile();
    }
  }

  Future<void> loadProfile() async {
    final user = _authUser ?? _ref.read(authProvider).user;
    if (user == null) {
      if (mounted) state = const AsyncValue.loading();
      return;
    }
    // Eagerly set current user data so UI has instant response without blank/frozen state
    if (mounted) state = AsyncValue.data(user);

    try {
      final total = await _pointsService.getTotalPoints(user.id);

      int gardenMinPoints = 0;
      try {
        final garden = _ref.read(gardenStateProvider).value;
        if (garden != null && garden.gardenLevel > 1) {
          gardenMinPoints = GardenState.pointsForLevel(garden.gardenLevel);
        }
      } catch (_) {}

      int discoveriesMinPoints = 0;
      try {
        final discoveries = _ref.read(discoveriesProvider).value;
        if (discoveries != null && discoveries.isNotEmpty) {
          for (final d in discoveries) {
            discoveriesMinPoints += d.rarity.totalPoints;
          }
        }
      } catch (_) {}

      // Always prefer the LARGEST across all sources to prevent level / point reset.
      final bestTotal = [
        total,
        user.totalPoints,
        gardenMinPoints,
        discoveriesMinPoints,
      ].reduce(math.max);

      final updated = user.copyWith(
        totalPoints: bestTotal,
        explorerLevel: UserProfile.calculateLevel(bestTotal),
      );
      if (mounted) {
        state = AsyncValue.data(updated);
        try {
          _ref.read(gardenStateProvider.notifier).syncWithPoints(bestTotal);
        } catch (_) {}
      }
      if (bestTotal > user.totalPoints) {
        try {
          _ref.read(authProvider.notifier).syncPoints(bestTotal);
        } catch (_) {}
      }
    } catch (_) {
      if (mounted) {
        state = AsyncValue.data(user);
        try {
          _ref.read(gardenStateProvider.notifier).syncWithPoints(user.totalPoints);
        } catch (_) {}
      }
    }
  }

  /// Self-healing reconciliation triggered when garden or discoveries update.
  Future<void> reconcileWithDiscoveriesAndGarden() async {
    final current = state.value ?? _authUser ?? _ref.read(authProvider).user;
    if (current == null) return;

    int gardenMinPoints = 0;
    try {
      final garden = _ref.read(gardenStateProvider).value;
      if (garden != null && garden.gardenLevel > 1) {
        gardenMinPoints = GardenState.pointsForLevel(garden.gardenLevel);
      }
    } catch (_) {}

    int discoveriesMinPoints = 0;
    try {
      final discoveries = _ref.read(discoveriesProvider).value;
      if (discoveries != null && discoveries.isNotEmpty) {
        for (final d in discoveries) {
          discoveriesMinPoints += d.rarity.totalPoints;
        }
      }
    } catch (_) {}

    final reconciledPoints = [
      current.totalPoints,
      gardenMinPoints,
      discoveriesMinPoints,
    ].reduce(math.max);

    if (reconciledPoints > current.totalPoints) {
      final reconciledLevel = UserProfile.calculateLevel(reconciledPoints);
      final updated = current.copyWith(
        totalPoints: reconciledPoints,
        explorerLevel: reconciledLevel,
      );
      if (mounted) state = AsyncValue.data(updated);
      try {
        _ref.read(authProvider.notifier).syncPoints(reconciledPoints);
      } catch (_) {}
      try {
        _ref.read(gardenStateProvider.notifier).syncWithPoints(reconciledPoints);
      } catch (_) {}
    }
  }

  Future<void> addPoints(int points, String reason, {String? referenceId}) async {
    final current = state.value ?? _authUser ?? _ref.read(authProvider).user;
    if (current == null) return;
    try {
      await _pointsService.awardPoints(
        current.id,
        points,
        reason,
        referenceId: referenceId,
      );

      final newTotal = current.totalPoints + points;
      final updated = current.copyWith(
        totalPoints: newTotal,
        explorerLevel: UserProfile.calculateLevel(newTotal),
      );

      if (mounted) {
        state = AsyncValue.data(updated);
      }
      // Check garden progression after point award
      await _ref.read(gardenStateProvider.notifier).syncWithPoints(newTotal);

      // Check achievements progression
      try {
        await _ref.read(achievementsProvider.notifier).checkProgression();
      } catch (e) {
        debugPrint('[Mossy] Error checking achievements after points: $e');
      }

      // Finally update and persist points in auth session state
      try {
        _ref.read(authProvider.notifier).addPoints(points);
      } catch (e) {
        debugPrint('[Mossy] Notice updating authProvider points: $e');
      }
    } catch (e) {
      debugPrint('[Mossy] Error adding points: $e');
    }
  }

  Future<void> updateProfile({String? username, String? avatarUrl}) async {
    final current = state.value ?? _authUser ?? _ref.read(authProvider).user;
    if (current == null) return;
    final updated = current.copyWith(
      username: username,
      avatarUrl: avatarUrl,
    );
    if (mounted) {
      state = AsyncValue.data(updated);
    }
    await _ref.read(authProvider.notifier).updateProfile(
      username: username,
      avatarUrl: avatarUrl,
    );
  }
}

/// Global provider for user profile. Watches both points service and active auth state.
final userProfileProvider =
    StateNotifierProvider<UserProfileNotifier, AsyncValue<UserProfile>>((ref) {
  final pointsService = ref.watch(pointsServiceProvider);
  final auth = ref.watch(authProvider);
  return UserProfileNotifier(pointsService, ref, auth.user);
});

// ============================================================================
// 3. COMPUTED & SELECTOR PROVIDERS
// ============================================================================

/// Returns the 4 most recent discoveries for home screen and quick preview.
final recentDiscoveriesProvider = Provider<List<Discovery>>((ref) {
  final discoveriesAsync = ref.watch(discoveriesProvider);
  return discoveriesAsync.maybeWhen(
    data: (list) => list.take(4).toList(),
    orElse: () => const [],
  );
});

/// Data structure summarizing collection statistics.
class DiscoveryStats {
  final int totalDiscoveries;
  final int uniqueSpecies;
  final int distinctFamilies;
  final int favoriteCount;
  final Map<String, int> familyCounts;
  final String? mostCommonFamily;

  const DiscoveryStats({
    this.totalDiscoveries = 0,
    this.uniqueSpecies = 0,
    this.distinctFamilies = 0,
    this.favoriteCount = 0,
    this.familyCounts = const {},
    this.mostCommonFamily,
  });
}

/// Computes discovery statistics across the user collection.
final discoveryStatsProvider = Provider<DiscoveryStats>((ref) {
  final discoveriesAsync = ref.watch(discoveriesProvider);

  return discoveriesAsync.maybeWhen(
    data: (list) {
      if (list.isEmpty) return const DiscoveryStats();

      final uniqueSpecies = list.map((d) => d.scientificName).toSet().length;
      final distinctFamilies =
          list.map((d) => d.family).where((f) => f.isNotEmpty).toSet();
      final favorites = list.where((d) => d.isFavorite).length;

      final familyMap = <String, int>{};
      for (final d in list) {
        if (d.family.isNotEmpty) {
          familyMap[d.family] = (familyMap[d.family] ?? 0) + 1;
        }
      }

      String? topFamily;
      int maxFamilyCount = 0;
      familyMap.forEach((family, count) {
        if (count > maxFamilyCount) {
          maxFamilyCount = count;
          topFamily = family;
        }
      });

      return DiscoveryStats(
        totalDiscoveries: list.length,
        uniqueSpecies: uniqueSpecies,
        distinctFamilies: distinctFamilies.length,
        favoriteCount: favorites,
        familyCounts: familyMap,
        mostCommonFamily: topFamily,
      );
    },
    orElse: () => const DiscoveryStats(),
  );
});

// ============================================================================
// 3. APP LOCALIZATION & PREFERENCES PROVIDER
// ============================================================================

/// Notifier managing active app locale (English / French) with SharedPreferences persistence.
class LocaleNotifier extends StateNotifier<Locale> {
  static const String _key = 'mossy_app_locale';

  LocaleNotifier() : super(_initialLocale()) {
    _loadSavedLocale();
  }

  static Locale _initialLocale() {
    try {
      final code = WidgetsBinding.instance.platformDispatcher.locale.languageCode;
      if (code == 'fr') return const Locale('fr');
    } catch (_) {}
    return const Locale('en');
  }

  Future<void> _loadSavedLocale() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      final code = prefs.getString(_key);
      if (code != null && code.isNotEmpty) {
        state = Locale(code);
      }
    } catch (_) {}
  }

  Future<void> setLocale(String languageCode) async {
    state = Locale(languageCode);
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString(_key, languageCode);
    } catch (_) {}
  }
}

/// Global provider for active app Locale.
final localeProvider = StateNotifierProvider<LocaleNotifier, Locale>((ref) {
  return LocaleNotifier();
});

// ============================================================================
// 4. ADVENTURE QUESTS ENGINE
// ============================================================================

/// Notifier that manages active quest state and XP rewards on discovery save.
class QuestNotifier extends StateNotifier<AsyncValue<List<QuestWithProgress>>> {
  final QuestService _service;
  final String _userId;
  final Ref _ref;

  QuestNotifier(this._service, this._userId, this._ref)
      : super(const AsyncValue.loading()) {
    loadQuests();
  }

  /// Loads (or refreshes) all active quests with the user's current progress.
  Future<void> loadQuests() async {
    try {
      final quests = await _service.getActiveQuestsWithProgress(_userId);
      if (!mounted) return;
      state = AsyncValue.data(quests);
    } catch (e, st) {
      if (!mounted) return;
      state = AsyncValue.error(e, st);
    }
  }

  /// Called whenever a plant is saved. Updates quest progress and awards XP
  /// for any quests newly completed by this discovery.
  ///
  /// Returns the number of quests completed so the UI can celebrate.
  Future<int> onDiscoverySaved(Discovery discovery) async {
    try {
      final completed =
          await _service.onDiscoverySaved(_userId, discovery);

      if (completed.isNotEmpty) {
        // Award XP for each completed quest.
        for (final def in completed) {
          try {
            await _ref
                .read(userProfileProvider.notifier)
                .addPoints(def.xpReward, 'quest_completed',
                    referenceId: def.id);
          } catch (e) {
            debugPrint('[Mossy] Quest XP award failed: $e');
          }
        }
      }

      // Always refresh the quest list after a save.
      await loadQuests();
      return completed.length;
    } catch (e) {
      debugPrint('[Mossy] QuestNotifier.onDiscoverySaved error: $e');
      return 0;
    }
  }
}

/// Global provider for Adventure Quests.
final questsProvider = StateNotifierProvider<QuestNotifier,
    AsyncValue<List<QuestWithProgress>>>((ref) {
  final service = ref.watch(questServiceProvider);
  final auth = ref.watch(authProvider);
  final userId = auth.user?.id ?? '';
  return QuestNotifier(service, userId, ref);
});

/// Tracks the currently active / primed quest for the plant scanner.
/// When set, the Explore screen prominently displays the quest goals,
/// and specimen identification evaluates if the scanned plant matches.
final activeQuestProvider = StateProvider<QuestDefinition?>((ref) => null);
