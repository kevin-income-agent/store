#!/usr/bin/env python3
"""
File Organizer Script
Automatically organizes files in a directory by type

Usage:
    python file_organizer.py /path/to/directory

Author: Kevin
GitHub: https://github.com/kevin-income-agent
"""

import os
import shutil
import sys
from pathlib import Path
from datetime import datetime

# File type categories
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'],
    'Spreadsheets': ['.xls', '.xlsx', '.csv', '.ods'],
    'Presentations': ['.ppt', '.pptx', '.odp'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv'],
    'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'],
    'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h', '.php', '.rb', '.go', '.rs'],
    'Executables': ['.exe', '.msi', '.dmg', '.pkg', '.deb', '.rpm'],
    'Data': ['.json', '.xml', '.yaml', '.yml', '.sql', '.db', '.sqlite']
}

def get_category(filename):
    """Determine file category based on extension"""
    ext = Path(filename).suffix.lower()
    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return 'Other'

def organize_directory(target_dir):
    """Organize files in target directory"""
    target_path = Path(target_dir)
    
    if not target_path.exists():
        print(f"Error: Directory '{target_dir}' does not exist.")
        return
    
    if not target_path.is_dir():
        print(f"Error: '{target_dir}' is not a directory.")
        return
    
    # Statistics
    stats = {category: 0 for category in FILE_TYPES.keys()}
    stats['Other'] = 0
    total_moved = 0
    
    # Create category folders
    for category in FILE_TYPES.keys():
        category_path = target_path / category
        category_path.mkdir(exist_ok=True)
    
    other_path = target_path / 'Other'
    other_path.mkdir(exist_ok=True)
    
    # Process files
    for item in target_path.iterdir():
        if item.is_file() and item.name != os.path.basename(__file__):
            category = get_category(item.name)
            destination = target_path / category / item.name
            
            # Handle duplicates
            if destination.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                new_name = f"{item.stem}_{timestamp}{item.suffix}"
                destination = target_path / category / new_name
            
            try:
                shutil.move(str(item), str(destination))
                stats[category] += 1
                total_moved += 1
                print(f"Moved: {item.name} → {category}/")
            except Exception as e:
                print(f"Error moving {item.name}: {e}")
    
    # Print summary
    print("\n" + "="*50)
    print("ORGANIZATION COMPLETE")
    print("="*50)
    print(f"Total files moved: {total_moved}")
    print("\nBreakdown:")
    for category, count in stats.items():
        if count > 0:
            print(f"  {category}: {count} files")
    print("="*50)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python file_organizer.py /path/to/directory")
        print("\nExample:")
        print("  python file_organizer.py ~/Downloads")
        print("  python file_organizer.py /home/user/Documents")
        sys.exit(1)
    
    target_directory = sys.argv[1]
    organize_directory(target_directory)
