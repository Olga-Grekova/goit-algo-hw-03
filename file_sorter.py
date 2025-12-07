import os
import shutil
import argparse
from pathlib import Path


def parse_arguments():
    parser = argparse.ArgumentParser(
        description='Recursively copy and sort files by extension'
    )
    parser.add_argument(
        'source_dir',
        type=str,
        help='Path to the source directory'
    )
    parser.add_argument(
        'dest_dir',
        type=str,
        nargs='?',
        default='dist',
        help='Path to the destination directory (default: dist)'
    )
    
    return parser.parse_args()


def create_destination_folder(dest_path, extension):

    folder_name = extension[1:] if extension else 'no_extension'
    subfolder_path = dest_path / folder_name
    
    try:
        subfolder_path.mkdir(parents=True, exist_ok=True)
        return subfolder_path
    except Exception as e:
        print(f"Error creating directory {subfolder_path}: {e}")
        raise


def copy_file(file_path, dest_folder):

    try:
        dest_file_path = dest_folder / file_path.name
        
        counter = 1
        original_name = dest_file_path.stem
        extension = dest_file_path.suffix
        
        while dest_file_path.exists():
            new_name = f"{original_name}_{counter}{extension}"
            dest_file_path = dest_folder / new_name
            counter += 1
        
        shutil.copy2(file_path, dest_file_path)
        print(f"Copied: {file_path} -> {dest_file_path}")
        
    except PermissionError:
        print(f"Permission denied: Cannot copy {file_path}")
    except Exception as e:
        print(f"Error copying file {file_path}: {e}")


def read_directory_recursive(source_path, dest_path):
    try:
        for item in source_path.iterdir():
            try:
                if item.is_dir():
                    print(f"Entering directory: {item}")
                    read_directory_recursive(item, dest_path)
                
                elif item.is_file():
                    extension = item.suffix.lower()
                    dest_folder = create_destination_folder(dest_path, extension)
                    copy_file(item, dest_folder)
                    
            except PermissionError:
                print(f"Permission denied: Cannot access {item}")
            except Exception as e:
                print(f"Error processing {item}: {e}")
                
    except PermissionError:
        print(f"Permission denied: Cannot access directory {source_path}")
    except FileNotFoundError:
        print(f"Directory not found: {source_path}")
    except Exception as e:
        print(f"Error reading directory {source_path}: {e}")


def main():
    try:
        args = parse_arguments()
        
        source_path = Path(args.source_dir)
        dest_path = Path(args.dest_dir)
        
        if not source_path.exists():
            print(f"Error: Source directory '{source_path}' does not exist")
            return
        
        if not source_path.is_dir():
            print(f"Error: '{source_path}' is not a directory")
            return
        
        try:
            dest_path.mkdir(parents=True, exist_ok=True)
            print(f"Destination directory: {dest_path.absolute()}")
        except Exception as e:
            print(f"Error creating destination directory: {e}")
            return
        
        print(f"\nStarting file sorting from '{source_path}' to '{dest_path}'...\n")
        read_directory_recursive(source_path, dest_path)
        print("\nFile sorting completed!")
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()