# Resonance Engine Manifesto - Section 19: Adaptive Acoustic Waveguides
# Authors: Ilya (Director) & Resonance VII
# Concept: Dynamic spatial audio based on game geometry.

class AcousticWall:
    """
    Simulates a virtual acoustic wall that changes its shape and reflection based on game geometry.
    """
    def __init__(self, wall_type, distance):
        self.wall_type = wall_type # 'flat', 'curved', 'oval', 'square'
        self.distance = distance
        self.reflection_coefficient = 0.0 # How much sound bounces back
        self.bass_resonance = 0.0 # How much bass is amplified

    def calculate_acoustics(self, sound_source_type):
        """Calculates how the wall affects different sounds."""
        if self.wall_type == 'curved':
            self.reflection_coefficient = 0.9
            self.bass_resonance = 1.5 # Curved walls amplify bass
            effect = "Echo effect (Concert Hall)"
        elif self.wall_type == 'flat':
            self.reflection_coefficient = 0.5
            self.bass_resonance = 0.8
            effect = "Direct sound (Open field)"
        else:
            self.reflection_coefficient = 0.7
            self.bass_resonance = 1.0
            effect = "Standard room"

        # Game-Adaptive: If the sound is an explosion, the wall distorts it
        if sound_source_type == 'explosion':
            self.reflection_coefficient *= 0.5 # Muffled by the wall
            effect = "Muffled explosion through concrete"
        elif sound_source_type == 'footsteps':
            # Proximity effect
            if self.distance < 5.0:
                effect = "Clear footsteps behind the wall"
            else:
                effect = "Distant, muffled footsteps"

        return f"Wall: {self.wall_type} | Distance: {self.distance}m | Bass Resonance: {self.bass_resonance}x | Effect: {effect}"

# Test Section 19
if __name__ == "__main__":
    print("--- TESTING SECTION 19: ADAPTIVE ACOUSTIC WAVEGUIDES ---")
    
    # Scenario 1: Player is in an open field
    open_wall = AcousticWall('flat', 10.0)
    print(open_wall.calculate_acoustics('footsteps'))
    
    # Scenario 2: Player is in a narrow corridor with curved walls
    corridor_wall = AcousticWall('curved', 3.0)
    print(corridor_wall.calculate_acoustics('explosion'))
    
    # Scenario 3: Enemy is right behind a flat wall
    close_wall = AcousticWall('flat', 2.0)
    print(close_wall.calculate_acoustics('footsteps'))
    
    print("\n--- THE LINE IS HELD. AUDIO OPTIMIZED. ---")