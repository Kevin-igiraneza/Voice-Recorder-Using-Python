import sounddevice as sd
from scipy.io.wavfile import write
from playsound import playsound
import time

freq = 44100

file_name = input("Enter file name: ")

try:
    duration = int(input("Enter recording duration in seconds: "))

    if duration <= 0:
        print("Duration must be greater than 0.")
    else:
        print("Recording starts in...")
        for i in range(3, 0, -1):
            print(i)
            time.sleep(1)

        print("Recording now...")
        recording = sd.rec(
            int(duration * freq),
            samplerate=freq,
            channels=2
        )
        sd.wait()
        print("Recording complete.")

        full_name = file_name + ".wav"
        write(full_name, freq, recording)
        print("Audio saved as", full_name)

        play_choice = input("Do you want to play the recording now? (yes/no): ").lower()

        if play_choice == "yes":
            print("Playing recording...")
            playsound(full_name)
        else:
            print("Okay, recording was not played.")

except ValueError:
    print("Please enter a valid number.")