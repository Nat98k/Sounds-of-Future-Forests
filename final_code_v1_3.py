import csv
import time
import pygame
from grove.grove_servo import GroveServo
from grove.grove_light_sensor_v1_2 import GroveLightSensor

class BirdDetector:
    def __init__(self, file_path):
        self.file_path = file_path
        self.audio_play_counters = {}
        self.bird_audio_mapping = {
            "Carrion Crow": '/home/bar/Bird sounds/Carrion_Crow_sound.mpga',
            "European Robin": '/home/bar/Bird sounds/Robin_sound.mpga',
            "House Sparrow": '',
            "Eurasian Magpie": '',
            "Common Buzzard": '',
            "Mallard": '',
            "Rock Pigeon": ''
        }
        
        # Initialize counters for each bird
        for bird_name in self.bird_audio_mapping:
            self.audio_play_counters[bird_name] = 0

    def play_audio(self, audio_file):
        pygame.mixer.init()
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play()

    def get_last_com_name(self):
        with open(self.file_path, 'r') as file:
            reader = csv.reader(file, delimiter=';')
            lines = list(reader)
            last_line = lines[-1] if lines else None
            return last_line[3] if last_line else None

    def delete_all_rows(self):
        # Truncate the file to delete all rows
        open(self.file_path, 'w').close()
        
    def get_bird_with_highest_counter(self):
        max_counter_bird = max(self.audio_play_counters, key=self.audio_play_counters.get)
        return max_counter_bird

    def run(self):
        try:
            while True:
                last_com_name = self.get_last_com_name()
                if last_com_name in self.bird_audio_mapping:
                    audio_file = self.bird_audio_mapping[last_com_name]
                    self.play_audio(audio_file)
                    self.audio_play_counters[last_com_name] += 1
                    self.delete_all_rows()

                print(last_com_name)  # Print the last read bird name or None if file is empty
                print(self.audio_play_counters)

                time.sleep(5)

        except KeyboardInterrupt:
            print("Script terminated by user.")
            pygame.mixer.quit()
        finally:
            pygame.mixer.quit()
            
    
def main():
    file_path = '/home/bar/BirdNET-Pi/BirdDB.txt'
    detector = BirdDetector(file_path)
    detector.run()
    
    #Get the highest bird count
    max_counter_bird = detector.get_bird_with_highest_counter()
    print(f"The bird with the highest counter is: {max_counter_bird}")

if __name__ == "__main__":
    main()