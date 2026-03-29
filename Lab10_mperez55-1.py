''''Name: Word Analyzer 
Author: Marvin Perez
Purpose: Unit 10 lab Word analyzer.
Date: 03/29/2026'''
from pathlib import Path
class WordAnalyzer:
    def __init__(self,filepath):
        self.__path = Path(filepath)
        self.__dictionary = {}
