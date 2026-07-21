import wave
import struct

filename = "blank_1s.wav"

sample_rate = 44100  # Hz
duration = 1          # seconds
channels = 1          # mono
sample_width = 2      # 16-bit audio

num_samples = sample_rate * duration

with wave.open(filename, "w") as wav:
    wav.setnchannels(channels)
    wav.setsampwidth(sample_width)
    wav.setframerate(sample_rate)

    # Write silence (all samples = 0)
    silence = struct.pack("<h", 0)
    wav.writeframes(silence * num_samples)

print(f"Created {filename}")