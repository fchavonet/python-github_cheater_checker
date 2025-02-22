<img  height="50px" align="right" src="https://raw.githubusercontent.com/fchavonet/fchavonet/main/resources/images/logo-python.png" alt="Python logo">

# GitHub Cheater Checker

## 🔖 Table of contents

<details>
        <summary>
        CLICK TO ENLARGE 😇
        </summary>
        📄 <a href="#description">Description</a>
        <br>
        🎓 <a href="#objectives">Objectives</a>
        <br>
        🔨 <a href="#tech-stack">Tech stack</a>
        <br>
        📂 <a href="#files-description">Files description</a>
        <br>
        💻 <a href="#installation_and_how_to_use">Installation and how to use</a>
        <br>
        🔧 <a href="#whats-next">What's next ?</a>
        <br>
        ♥️ <a href="#thanks">Thanks</a>
        <br>
        👷 <a href="#authors">Authors</a>
</details>

## 📄 <span id="description">Description</span>

GitHub Cheater Checker is a command-line tool designed to detect plagiarism or cheating in GitHub repositories. It automates the comparison of code by analyzing the content of files across different repositories and providing a similarity report. This helps ensure fairness among students by identifying potential cases of code duplication.

This tool was developed as part of my role as a Software Engineer (SWE) and educational supervisor at Holberton School to maintain academic integrity and streamline the detection process.

## 🎓 <span id="objectives">Objectives</span>

The goal of this project is to provide an efficient and user-friendly command-line tool for comparing GitHub repositories. It generates clear and detailed reports with color-coded outputs to highlight varying levels of similarity. Additionally, it supports GitHub authentication tokens to bypass API rate limits, making it practical for analyzing large repositories.

## 🔨 <span id="tech-stack">Tech stack</span>

<p align="left">
    <img src="https://img.shields.io/badge/PYTHON-3776ab?logo=python&logoColor=white&style=for-the-badge" alt="Python badge">
    <img src="https://img.shields.io/badge/GIT-f05032?logo=git&logoColor=white&style=for-the-badge" alt="Git badge">
    <img src="https://img.shields.io/badge/GITHUB-181717?logo=github&logoColor=white&style=for-the-badge" alt="GitHub badge">
</p>

## 📂 <span id="files-description">File description</span>

| **FILE**           | **DESCRIPTION**                                     |
| :----------------: | --------------------------------------------------- |
| `assets`           | Contains the resources required for the repository. |
| `main.py`          | Main script that runs the program.                  |
| `requirements.txt` | List of dependencies required for the script.       |
| `tests`            | Test folder containing example cases.               |
| `.gitignore`       | Specifies files and folders to be ignored by Git.   |
| `README.md`        | The readme file you are currently reading 😉.       |

## 💻 <span id="installation_and_how_to_use">Installation and how to use</span>

**Instalation:**


1. Clone this repository:
    - Open your preferred Terminal.
    - Navigate to the directory where you want to clone the repository.
    - Run the following command:

```
git clone https://github.com/fchavonet/python-github_cheater_checker.git
```

2. Open the repository you've just cloned.

3. Create a virtual environment:

```
python -m venv venv
```

4. Activate the virtual environment:

```
source venv/bin/activate
```

5. Install dependencies:

```
pip install -r requirements.txt
```

**How to use:**

1. Run the script:

```
python main.py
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

**Interpreting the results:**

Studies conducted within the Holberton School framework have shown that a similarity score above 70% is often an indication of partial code duplication, whereas scores below this threshold typically reflect normal similarities due to common coding practices.

<p align="center">
    <img src="./assets/images/screenshot-tests.webp" alt="Tests screenshot">
</p>

## 🔧 <span id="whats-next">What's next ?</span>

- Add the possibility of excluding comments from the comparison.
- Export reports in a structured format (CSV or JSON).
- Improve error messages to provide clearer and more actionable feedback when issues arise.
- Improve performance for large repositories.
- Implement a graphical user interface (GUI) for easier use.

## ♥️ <span id="thanks">Thanks</span>

- The Holberton School team for their continuous support and feedback.
- My students who tested the tool and provided valuable insights.

## 👷 <span id="authors">Authors</span>

**Fabien CHAVONET**
- Github: [@fchavonet](https://github.com/fchavonet)
