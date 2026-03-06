import sounddevice as sd
from audio.sound_synth import white_noise

def main():
    sound = white_noise()
    
    sd.play(sound)
    sd.wait()

if __name__ == "__main__":
    main()