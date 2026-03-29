''''Name: Word Analyzer 
Author: Marvin Perez
Purpose: Unit 10 lab Word analyzer.
Analyzes the frequency of words in a text file and prints the results.
Date: 03/29/2026'''
from pathlib import Path
import string


class WordAnalyzer:
    def __init__(self,filepath):
        self.__path = Path(filepath)
        self.__frequencies = {}

    def process_file(self):
            try:
                if not self.__path.exists():
                    raise FileNotFoundError(f"File not found: {self.__path}")   
                            
                translator = str.maketrans('','', string.punctuation)

                with self.__path.open() as file:
                    for line in file:
                        line = line.lower()
                        line = line.translate(translator)
                        words = line.split()
                        
                        for word in words:
                            if word in self.__frequencies:
                                self.__frequencies[word] += 1
                            else:
                                self.__frequencies[word] = 1

                return True
            
            except FileNotFoundError as e:
                print(f"Error: {e}")
                return False
            
    def print_report(self):
        frequencies_sorted = sorted(self.__frequencies.keys())
        for word in frequencies_sorted:
            print(f"{word}:: {self.__frequencies[word]}")




