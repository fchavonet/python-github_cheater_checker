# Built-in modules.
import base64
import difflib
import sys

# Third-party modules.
import maskpass
import requests
from tqdm import tqdm

# ANSI color codes.
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"

RESET = "\033[0m"


def fetch_github_content(username, repository, path="", token=None):
    """
    Fetches the content (files/folders) from a GitHub repository at a given path.
    """

    # Construct the GitHub API URL.
    url = f"https://api.github.com/repos/{username}/{repository}/contents/{path}"
    headers = {"Accept": "application/vnd.github.v3+json"}

    # Add authentication token if provided.
    if token:
        headers["Authorization"] = f"token {token}"

    try:
        # Send HTTP GET request to GitHub API.
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        # Handle request errors.
        print(f"Error fetching {path} from {username}/{repository}: {e}.")
        return None


def get_all_files_recursively(username, repository, path="", token=None):
    """
    Recursively retrieves all file paths from a GitHub repository.
    """

    # Dictionary to store file names and paths.
    files = {}
    # Stack for directory traversal.
    stack = [path]

    while stack:
        # Get the next path to process.
        current_path = stack.pop()
        content = fetch_github_content(username, repository, current_path, token)

        if not content:
            # Skip if content retrieval fails.
            continue

        # Handle case where content is a single file.
        if isinstance(content, dict) and content.get("type") == "file":
            filename = content["name"]
            files[filename] = content["path"]
            continue

        # Handle case where content is a list (directory with files/folders).
        if isinstance(content, list):
            for item in content:
                if item["type"] == "file":
                    filename = item["name"]
                    files[filename] = item["path"]
                elif item["type"] == "dir":
                    stack.append(item["path"])

    return files


def decode_file_content(file_content):
    """
    Decodes the content of a file fetched from GitHub (base64 encoded).
    """

    try:
        return base64.b64decode(file_content).decode("utf-8")
    except Exception:
        # Return empty string for binary or unsupported files.
        return ""


def compare_texts(code1, code2):
    """
    Compares two textual contents and returns the percentage similarity.
    """

    return difflib.SequenceMatcher(None, code1, code2).ratio() * 100


def color_similarity(similarity):
    """
    Color the similarity percentage: green if < 70%, red if >= 70%.
    """

    if similarity < 70:
        return f"{GREEN}{similarity:.2f}%{RESET}"
    else:
        return f"{RED}{similarity:.2f}%{RESET}"


def compare_repositories(username1, username2, repository1, repository2, token=None):
    """
    Compare all files with the same name in two different repositories.
    """

    print(f"{YELLOW}\nFetching file lists...{RESET}")

    # Parse the first repository input (repository plus optional path).
    repository1_parts = repository1.strip("/").split("/", 1)
    repository1_name = repository1_parts[0]
    repository1_path = repository1_parts[1] if len(repository1_parts) > 1 else ""

    # Parse the second repository input (repository plus optional path).
    repository2_parts = repository2.strip("/").split("/", 1)
    repository2_name = repository2_parts[0]
    repository2_path = repository2_parts[1] if len(repository2_parts) > 1 else ""

    # Retrieve all files from both repositories, restricted (if any) by the parsed paths.
    files1 = get_all_files_recursively(username1, repository1_name, repository1_path, token)
    files2 = get_all_files_recursively(username2, repository2_name, repository2_path, token)

    # Find files with matching names in both repositories.
    matching_filenames = set(files1.keys()).intersection(set(files2.keys()))

    # If no matching files are found, exit early.
    if not matching_filenames:
        print("\nNo matching filenames found between the repositories.")
        return [], 0, 0, 0

    # Initialize variables for similarity calculation.
    file_count = 0
    report = []
    skipped_files = 0
    total_similarity = 0

    # Create a progress bar for file comparison.
    with tqdm(
        total=len(matching_filenames),
        desc="Comparing files",
        bar_format="{desc}: {percentage:3.0f}%|{bar}| {n_fmt}/{total_fmt} files",
        ncols=80
    ) as progress_bar:

        # Iterate through each matching file.
        for filename in matching_filenames:
            file1_path = files1[filename]
            file2_path = files2[filename]

            # Fetch file content from both repositories.
            file1_data = fetch_github_content(username1, repository1_name, file1_path, token)
            file2_data = fetch_github_content(username2, repository2_name, file2_path, token)

            # Check if both files were successfully retrieved.
            if file1_data and file2_data:
                # Decode file content (GitHub API returns base64-encoded content).
                file1_content = decode_file_content(file1_data.get("content", ""))
                file2_content = decode_file_content(file2_data.get("content", ""))

                # Compare file contents if both are non-empty.
                if file1_content and file2_content:
                    similarity = compare_texts(file1_content, file2_content)
                    total_similarity += similarity
                    file_count += 1

                    # Format similarity percentage with color.
                    colored_sim = color_similarity(similarity)
                    report.append(f"- {filename}: {colored_sim}")
                else:
                    # Skip files with no content.
                    skipped_files += 1
            else:
                # Skip files that could not be retrieved.
                skipped_files += 1

            # Update progress bar.
            progress_bar.update(1)

    # Calculate average similarity across all compared files
    average_similarity = (total_similarity / file_count) if file_count > 0 else 0

    return average_similarity, file_count, report, skipped_files


def main():
    """
    Main function.
    """

    # Display program title.
    print(f"\n{YELLOW}{"=" * 22}")
    print("GitHub Cheater Checker")
    print(f"{"=" * 22}{RESET}\n")

    try:
        # Prompt for the first student's GitHub username.
        print("Enter the GitHub username of the first student: ", end="")
        sys.stdout.flush()
        sys.stdout.write(CYAN)
        username1 = input().strip()
        sys.stdout.write(RESET)

        # Prompt for the first student's repository name (with optional subpath).
        print(f"Enter the name of the first student repository (optionally include a sub-folder path): ", end="")
        sys.stdout.flush()
        sys.stdout.write(CYAN)
        repository1 = input().strip()
        sys.stdout.write(RESET)

        # Prompt for the second student's GitHub username.
        print("\nEnter the GitHub username of the second student: ", end="")
        sys.stdout.flush()
        sys.stdout.write(CYAN)
        username2 = input().strip()
        sys.stdout.write(RESET)

        # Prompt for the second student's repository name (with optional subpath).
        print(f"Enter the name of the second student repository (optionally include a sub-folder path): ", end="")
        sys.stdout.flush()
        sys.stdout.write(CYAN)
        repository2 = input().strip()
        sys.stdout.write(RESET)

        # Prompt for an optional GitHub token to avoid API rate limits.
        print(f"\n{YELLOW}NOTE: for large repository or to avoid rate limits, a GitHub token is recommended.{RESET}")
        print("Enter your GitHub token (leave blank if you don't have one): ", end="")
        sys.stdout.flush()
        sys.stdout.write(CYAN)
        # Mask input for security.
        token_input = maskpass.askpass(prompt="", mask="*")
        # Convert empty input to None.
        token = token_input.strip() or None
        sys.stdout.write(RESET)

        # Compare repositories and retrieve similarity report.
        average_similarity, file_count, report, skipped_files = compare_repositories(username1, username2, repository1, repository2, token)

        # Display results if files were compared.
        if file_count > 0:
            print(f"\n{YELLOW}Similarity Report:{RESET}")
            print(f"{YELLOW}{"=" * 18}{RESET}")

            for line in report:
                print(line)

            # Display summary of the comparison.
            print(f"\n{YELLOW}Summary:{RESET}")
            print(f"{YELLOW}{"=" * 8}{RESET}")
            print(f"Total files compared: {file_count}")
            print(f"Skipped files: {skipped_files}")
            print(f"Average similarity: {color_similarity(average_similarity)}\n")
        else:
            print("No comparable files found.\n")

    except KeyboardInterrupt:
        # Handle user interruption (Ctrl+C).
        print(f"\n\n{RED}Program interrupted by user.")
        print(f"Exit cleanly.\n{RESET}")
        sys.exit(0)


# Run the main function when the script is executed.
if __name__ == "__main__":
    main()
