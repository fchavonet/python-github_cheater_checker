# GitHub Cheater Checker

## Description

GitHub Cheater Checker is a command-line tool designed to detect plagiarism or cheating in GitHub repositories. It automates the comparison of code by analyzing the content of files across different repositories and providing a similarity report. This helps ensure fairness among students by identifying potential cases of code duplication.

This tool was developed as part of my role as a Software Engineer (SWE) and Educational Manager at Holberton School to maintain academic integrity and streamline the detection process.

## Objectives

- Provide an efficient and user-friendly command-line tool for comparing GitHub repositories.
- Generate clear and detailed reports with color-coded outputs to highlight varying levels of similarity.
- Support GitHub authentication tokens to bypass API rate limits.
- Ensure scalability for analyzing large repositories.
- Maintain academic integrity by detecting potential cases of code duplication.

## Tech Stack

![Python badge](https://img.shields.io/badge/PYTHON-3776ab?logo=python&logoColor=white&style=for-the-badge)
![Bash badge](https://img.shields.io/badge/BASH-4eaa25?logo=gnubash&logoColor=white&style=for-the-badge)
![Git badge](https://img.shields.io/badge/GIT-f05032?logo=git&logoColor=white&style=for-the-badge)
![GitHub badge](https://img.shields.io/badge/GITHUB-181717?logo=github&logoColor=white&style=for-the-badge)

## File Description

| **FILE**                    | **DESCRIPTION**                                     |
| :-------------------------: | --------------------------------------------------- |
| `assets`                    | Contains the resources required for the repository. |
| `github_cheater_checker.py` | Main script that runs the program.                  |
| `requirements.txt`          | List of dependencies required for the script.       |
| `tests`                     | Test folder containing example cases.               |
| `.gitignore`                | Specifies files and folders to be ignored by Git.   |
| `README.md`                 | The README file you are currently reading 😉.       |

## Installation & Usage

### Installation

1. Clone this repository:
    - Open your preferred Terminal.
    - Navigate to the directory where you want to clone the repository.
    - Run the following command:

```
git clone https://github.com/fchavonet/python-github_cheater_checker.git
```

2. Open the cloned repository.

3. Create a virtual environment:

```
python3 -m venv venv
```

4. Activate the virtual environment:

```
source venv/bin/activate
```

> On Windows: `venv\Scripts\activate`.

5. Install dependencies:

```
pip install -r requirements.txt
```

### Usage

1. Run the script:

```
python github_cheater_checker.py
```

2. Enter the required information when prompted:
    - Provide the GitHub usernames and repositories of the two students.
    - Optionally, enter a GitHub token for authentication (recommended for large repositories).

3. Wait for the program to execute.

4. Review the results:
    - Similarity percentages will be displayed using color-coded outputs:
        - Green for low similarity.
        - Red for high similarity (possible plagiarism).
    - A summary report will be generated showing the average similarity score and the number of files analyzed.

5. Test with example files:

    - GitHub username:
    ```
    fchavonet
    ```

    - Repository paths :
    ```
    python-github_cheater_checker/tests/first_folder_to_compare/
    ```

    ```
    python-github_cheater_checker/tests/second_folder_to_compare/
    ```

    - This setup allows you to compare predefined test cases with known similarity levels.

> Studies conducted within the Holberton School framework have shown that a similarity score above 70% is often an indication of partial code duplication, whereas scores below this threshold typically reflect normal similarities due to common coding practices.

<p align="center">
    <img src="./assets/images/screenshot.webp" alt="Screenshot">
</p>

## What's Next?

- Add the possibility of excluding comments from the comparison.
- Export reports in a structured format (CSV or JSON).
- Improve error messages to provide clearer and more actionable feedback when issues arise.
- Improve performance for large repositories.
- Implement a graphical user interface (GUI) for easier use.

## Thanks

- The Holberton School team for their continuous support and feedback.
- My students who tested the tool and provided valuable insights.

## Author(s)

**Fabien CHAVONET**
- GitHub: [@fchavonet](https://github.com/fchavonet)
