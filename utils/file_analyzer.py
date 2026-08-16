"""File Analysis Utilities"""

import os
from pathlib import Path
from typing import List, Dict, Any


class FileAnalyzer:
    """Analyzes files and extracts metadata"""

    LANGUAGE_EXTENSIONS = {
        '.py': 'python',
        '.js': 'javascript',
        '.ts': 'typescript',
        '.jsx': 'javascript',
        '.tsx': 'typescript',
        '.java': 'java',
        '.go': 'go',
        '.rs': 'rust',
        '.cpp': 'cpp',
        '.c': 'c',
        '.cs': 'csharp',
        '.php': 'php',
        '.rb': 'ruby',
        '.swift': 'swift',
        '.kt': 'kotlin',
        '.scala': 'scala',
        '.sql': 'sql',
        '.html': 'html',
        '.css': 'css',
        '.scss': 'scss',
        '.json': 'json',
        '.yaml': 'yaml',
        '.yml': 'yaml',
        '.xml': 'xml',
        '.md': 'markdown',
        '.sh': 'bash',
        '.bat': 'batch'
    }

    IGNORED_DIRS = {
        'node_modules', 'venv', '.venv', 'env', '__pycache__',
        '.git', '.svn', 'dist', 'build', 'target', '.idea',
        '.vscode', 'coverage', '.pytest_cache'
    }

    @staticmethod
    def analyze_file(file_path: str, content: str) -> Dict[str, Any]:
        """Extract metadata from a file"""
        path = Path(file_path)

        extension = path.suffix.lower()
        language = FileAnalyzer.LANGUAGE_EXTENSIONS.get(extension, 'unknown')

        lines = content.split('\n')
        loc = len([line for line in lines if line.strip() and not line.strip().startswith('#')])

        return {
            'name': path.name,
            'path': str(path),
            'extension': extension,
            'language': language,
            'size': len(content),
            'lines': len(lines),
            'loc': loc,  # Lines of code (excluding empty and comments - simplified)
        }

    @staticmethod
    def find_code_files(directory: Path, recursive: bool = True) -> List[Path]:
        """Find all code files in a directory"""
        code_files = []

        if recursive:
            for root, dirs, files in os.walk(directory):
                # Remove ignored directories from the search
                dirs[:] = [d for d in dirs if d not in FileAnalyzer.IGNORED_DIRS]

                for file in files:
                    file_path = Path(root) / file
                    if FileAnalyzer._is_code_file(file_path):
                        code_files.append(file_path)
        else:
            for file_path in directory.iterdir():
                if file_path.is_file() and FileAnalyzer._is_code_file(file_path):
                    code_files.append(file_path)

        return sorted(code_files)

    @staticmethod
    def _is_code_file(file_path: Path) -> bool:
        """Check if a file is a code file"""
        extension = file_path.suffix.lower()
        return extension in FileAnalyzer.LANGUAGE_EXTENSIONS

    @staticmethod
    def get_language(file_path: str) -> str:
        """Get programming language from file extension"""
        extension = Path(file_path).suffix.lower()
        return FileAnalyzer.LANGUAGE_EXTENSIONS.get(extension, 'unknown')
