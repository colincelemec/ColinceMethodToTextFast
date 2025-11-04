"""
Sound effects module for the typing game.
This module provides simple sound feedback using system beeps.
For better sound effects, install pygame: pip install pygame
"""

import sys
import platform

class SoundManager:
    def __init__(self):
        self.sound_enabled = True
        self.use_pygame = False

        # Try to import pygame for better sounds
        try:
            import pygame
            pygame.mixer.init()
            self.use_pygame = True
            self.setup_pygame_sounds()
        except ImportError:
            print("pygame not installed. Using system beeps for sound effects.")
            print("For better sound effects, install pygame: pip install pygame")

    def setup_pygame_sounds(self):
        """Setup pygame sound effects"""
        try:
            import pygame

            # Generate simple beep sounds programmatically
            # Success sound - higher pitch, longer
            self.success_sound = self.generate_tone(800, 200)

            # Error sound - lower pitch, shorter
            self.error_sound = self.generate_tone(300, 100)

            # Key press sound - very short, mid pitch
            self.keypress_sound = self.generate_tone(600, 50)

        except Exception as e:
            print(f"Could not setup pygame sounds: {e}")
            self.use_pygame = False

    def generate_tone(self, frequency, duration):
        """Generate a simple tone using pygame"""
        try:
            import pygame
            import numpy as np

            sample_rate = 22050
            n_samples = int(round(duration * sample_rate / 1000))

            # Generate sine wave
            buf = np.sin(2 * np.pi * frequency * np.linspace(0, duration / 1000, n_samples))

            # Apply envelope to prevent clicks
            envelope = np.ones_like(buf)
            fade_samples = min(100, n_samples // 10)
            envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
            envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
            buf = buf * envelope

            # Convert to 16-bit integers
            buf = (buf * 32767).astype(np.int16)

            # Create stereo sound
            stereo_buf = np.column_stack((buf, buf))

            sound = pygame.sndarray.make_sound(stereo_buf)
            sound.set_volume(0.3)

            return sound
        except Exception as e:
            print(f"Error generating tone: {e}")
            return None

    def play_success(self):
        """Play success sound"""
        if not self.sound_enabled:
            return

        if self.use_pygame and hasattr(self, 'success_sound') and self.success_sound:
            try:
                self.success_sound.play()
            except:
                self.system_beep()
        else:
            self.system_beep()

    def play_error(self):
        """Play error sound"""
        if not self.sound_enabled:
            return

        if self.use_pygame and hasattr(self, 'error_sound') and self.error_sound:
            try:
                self.error_sound.play()
            except:
                self.system_beep()
        else:
            self.system_beep()

    def play_keypress(self):
        """Play keypress sound"""
        if not self.sound_enabled:
            return

        if self.use_pygame and hasattr(self, 'keypress_sound') and self.keypress_sound:
            try:
                # Only play occasionally to avoid overwhelming
                import random
                if random.random() < 0.3:  # 30% chance
                    self.keypress_sound.play()
            except:
                pass

    def system_beep(self):
        """Play system beep sound"""
        try:
            if platform.system() == "Windows":
                import winsound
                winsound.Beep(800, 200)
            elif platform.system() == "Darwin":  # macOS
                sys.stdout.write('\a')
                sys.stdout.flush()
            else:  # Linux
                sys.stdout.write('\a')
                sys.stdout.flush()
        except:
            pass

    def toggle_sound(self):
        """Toggle sound on/off"""
        self.sound_enabled = not self.sound_enabled
        return self.sound_enabled

    def is_enabled(self):
        """Check if sound is enabled"""
        return self.sound_enabled


# Singleton instance
_sound_manager = None

def get_sound_manager():
    """Get or create the sound manager instance"""
    global _sound_manager
    if _sound_manager is None:
        _sound_manager = SoundManager()
    return _sound_manager


if __name__ == "__main__":
    # Test sounds
    print("Testing sound effects...")
    sm = get_sound_manager()

    print("Playing success sound...")
    sm.play_success()

    import time
    time.sleep(0.5)

    print("Playing error sound...")
    sm.play_error()

    time.sleep(0.5)

    print("Playing keypress sound...")
    sm.play_keypress()

    print("Sound test complete!")
