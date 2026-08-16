"""Example test file to demonstrate the AI Code Review Agent"""

import unittest
from agents.security_agent import SecurityAgent
from agents.performance_agent import PerformanceAgent
from utils.file_analyzer import FileAnalyzer


class TestCodeReviewSystem(unittest.TestCase):
    """Test cases for the code review system"""

    def test_file_analyzer(self):
        """Test file analysis functionality"""
        code = """
def example_function():
    x = 1
    y = 2
    return x + y
"""
        file_info = FileAnalyzer.analyze_file("test.py", code)

        self.assertEqual(file_info['language'], 'python')
        self.assertEqual(file_info['extension'], '.py')
        self.assertGreater(file_info['loc'], 0)

    def test_language_detection(self):
        """Test language detection from extensions"""
        self.assertEqual(FileAnalyzer.get_language('test.py'), 'python')
        self.assertEqual(FileAnalyzer.get_language('app.js'), 'javascript')
        self.assertEqual(FileAnalyzer.get_language('Main.java'), 'java')
        self.assertEqual(FileAnalyzer.get_language('unknown.xyz'), 'unknown')


if __name__ == '__main__':
    unittest.main()
