class LevelManager:
    """Controls infinite level progression and difficulty scaling."""

    def __init__(self, start_level=1):
        self.level = max(1, int(start_level))
        self.wave = 1
        self.kills = 0
        self.base_kills = 6

    @property
    def kills_required(self):
        # Difficulty grows, but with a soft cap so very high levels stay playable.
        return min(22, self.base_kills + self.level + (self.wave - 1) * 2)

    @property
    def max_waves(self):
        # Longer stages at higher levels, capped for pacing.
        return min(6, 2 + (self.level - 1) // 4)

    @property
    def spawn_rate(self):
        # Lower value = faster spawning. Never goes below 28 frames.
        return max(28, 90 - self.level * 2 - self.wave * 3)

    @property
    def enemy_type2_chance(self):
        return min(0.55, 0.18 + self.level * 0.012 + self.wave * 0.02)

    @property
    def item_chance(self):
        return min(0.30, 0.15 + self.level * 0.004)

    def reset_level(self):
        self.wave = 1
        self.kills = 0

    def add_kill(self):
        self.kills += 1

    def wave_complete(self):
        return self.kills >= self.kills_required

    def next_wave(self):
        self.wave += 1
        self.kills = 0
        return self.wave

    def next_level(self):
        self.level += 1
        self.reset_level()
        return self.level

    def difficulty(self):
        return {
            "spawn_rate": self.spawn_rate,
            "enemy_type2_chance": self.enemy_type2_chance,
            "enemy_speed_bonus": min(2.2, self.level * 0.035),
            "enemy_health_bonus": min(4, (self.level - 1) // 8),
        }
