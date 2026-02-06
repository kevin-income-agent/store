#!/usr/bin/env python3
"""
Bulk File Renamer
Rename multiple files with pattern matching and sequencing

Usage:
    python bulk_renamer.py /path/to/directory [options]

Options:
    --prefix TEXT       Add prefix to filenames
    --suffix TEXT       Add suffix before extension
    --replace OLD NEW   Replace OLD with NEW in filenames
    --seq               Add sequential numbers
    --lower             Convert to lowercase
    --upper             Convert to uppercase

Examples:
    python bulk_renamer.py ./photos --prefix "vacation_"
    python bulk_renamer.py ./docs --replace "draft" "final"
    python bulk_renamer.py ./images --seq --suffix "_edited"

Author: Kevin
GitHub: https://github.com/kevin-income-agent
"""

import os
import re
import sys
import argparse
from pathlib import Path

def add_prefix(files, directory, prefix):
    """Add prefix to all files"""
    renamed = []
    for file in files:
        old_path = directory / file
        new_name = prefix + file
        new_path = directory / new_name
        
        if new_path.exists():
            print(f"Skipped {file}: target exists")
            continue
            
        os.rename(old_path, new_path)
        renamed.append((file, new_name))
    return renamed

def add_suffix(files, directory, suffix):
    """Add suffix before extension"""
    renamed = []
    for file in files:
        old_path = directory / file
        stem = Path(file).stem
        ext = Path(file).suffix
        new_name = stem + suffix + ext
        new_path = directory / new_name
        
        if new_path.exists():
            print(f"Skipped {file}: target exists")
            continue
            
        os.rename(old_path, new_path)
        renamed.append((file, new_name))
    return renamed

def replace_text(files, directory, old, new):
    """Replace text in filenames"""
    renamed = []
    for file in files:
        if old not in file:
            continue
        old_path = directory / file
        new_name = file.replace(old, new)
        new_path = directory / new_name
        
        if new_path.exists():
            print(f"Skipped {file}: target exists")
            continue
            
        os.rename(old_path, new_path)
        renamed.append((file, new_name))
    return renamed

def add_sequence(files, directory, start=1):
    """Add sequential numbers to files"""
    renamed = []
    digits = len(str(len(files) + start - 1))
    
    for i, file in enumerate(files, start):
        old_path = directory / file
        stem = Path(file).stem
        ext = Path(file).suffix
        new_name = f"{stem}_{str(i).zfill(digits)}{ext}"
        new_path = directory / new_name
        
        if new_path.exists():
            print(f"Skipped {file}: target exists")
            continue
            
        os.rename(old_path, new_path)
        renamed.append((file, new_name))
    return renamed

def change_case(files, directory, case='lower'):
    """Change filename case"""
    renamed = []
    for file in files:
        old_path = directory / file
        new_name = file.lower() if case == 'lower' else file.upper()
        new_path = directory / new_name
        
        if new_path.exists():
            print(f"Skipped {file}: target exists")
            continue
            
        os.rename(old_path, new_path)
        renamed.append((file, new_name))
    return renamed

def main():
    parser = argparse.ArgumentParser(description='Bulk File Renamer')
    parser.add_argument('directory', help='Target directory')
    parser.add_argument('--prefix', help='Add prefix to filenames')
    parser.add_argument('--suffix', help='Add suffix before extension')
    parser.add_argument('--replace', nargs=2, metavar=('OLD', 'NEW'), help='Replace text')
    parser.add_argument('--seq', action='store_true', help='Add sequential numbers')
    parser.add_argument('--lower', action='store_true', help='Convert to lowercase')
    parser.add_argument('--upper', action='store_true', help='Convert to uppercase')
    parser.add_argument('--ext', help='Only process files with this extension (e.g., .txt)')
    
    args = parser.parse_args()
    
    target_dir = Path(args.directory)
    if not target_dir.exists():
        print(f"Error: Directory '{args.directory}' does not exist.")
        return
    
    # Get files
    files = [f.name for f in target_dir.iterdir() if f.is_file() and f.name != os.path.basename(__file__)]
    
    # Filter by extension if specified
    if args.ext:
        files = [f for f in files if f.endswith(args.ext)]
    
    if not files:
        print("No files found to rename.")
        return
    
    print(f"Found {len(files)} files to process")
    print("-" * 50)
    
    renamed = []
    
    # Apply transformations
    if args.prefix:
        renamed = add_prefix(files, target_dir, args.prefix)
        files = [new for old, new in renamed] if renamed else files
    
    if args.suffix:
        renamed = add_suffix(files, target_dir, args.suffix)
        files = [new for old, new in renamed] if renamed else files
    
    if args.replace:
        renamed = replace_text(files, target_dir, args.replace[0], args.replace[1])
        files = [new for old, new in renamed] if renamed else files
    
    if args.seq:
        renamed = add_sequence(files, target_dir)
        files = [new for old, new in renamed] if renamed else files
    
    if args.lower:
        renamed = change_case(files, target_dir, 'lower')
    elif args.upper:
        renamed = change_case(files, target_dir, 'upper')
    
    # Summary
    print("\n" + "="*50)
    print("RENAME OPERATION COMPLETE")
    print("="*50)
    if renamed:
        print(f"\nTotal files renamed: {len(renamed)}")
        print("\nChanges:")
        for old, new in renamed[:10]:  # Show first 10
            print(f"  {old} → {new}")
        if len(renamed) > 10:
            print(f"  ... and {len(renamed) - 10} more")
    else:
        print("\nNo files were renamed.")
    print("="*50)

if __name__ == "__main__":
    main()
