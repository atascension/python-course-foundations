# Start here

Welcome to Python Foundations! In this course, you’ll read short Python examples and build and run a small program.

## Definition

A **local copy** is a copy of the course files saved on your own computer.

## Why It Exists

A local copy gives you files you can open, run, and edit on your own computer. The download keeps the lessons in order and each example beside its instructions. You can save your edits in that copy without changing the course files on GitHub.

## Anatomy

**GitHub** is a website where people share code and other files. A **repository**, or **repo**, keeps those files together. This course’s repository contains numbered folders. For example, `00_start_here` contains this `lesson.md` and the companion file `start_here.py`.

- `.md` identifies a **Markdown** file, plain text with marks for headings and lists. You can read it with a text editor.
- `.py` identifies a Python **script**, a file Python can read and run.

A **ZIP file** bundles several files and folders into a single download. To **extract** or **unzip** it means to copy its contents into a regular folder. For example, if a ZIP contains a folder called `class_notes`, extracting it gives you a `class_notes` folder you can open directly.

A **comment** is a note for the person reading a script. The `#` starts this comment, which tells you what to open next.

```python
# Open 01_what_is_python/lesson.md to start the first Python lesson.
```

Python skips comments. A script with only this line displays nothing when it runs. [Python documentation on comments](https://docs.python.org/3/reference/lexical_analysis.html#comments)

## Practical Example

### Download the ZIP

1. Open the [Python Foundations repository](https://github.com/atascension/python-course-foundations).
2. Above the file list, choose **Code**, then **Download ZIP**. [GitHub’s download instructions](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)
3. In your **file manager**, the app you use to find files and folders, open the folder where your browser saved the download, usually **Downloads**. Look for `python-course-foundations-main.zip`. If you already see an extracted `python-course-foundations-main` folder, skip to step 5.
4. Extract the file using the steps for your computer.

   - **Windows.** In File Explorer, right-click the ZIP file and choose **Extract All**. Choose where to save the files, then select **Extract**. [Microsoft’s ZIP instructions](https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/zip-and-unzip-files)
   - **macOS.** In Finder, double-click the ZIP file. The extracted folder appears next to the ZIP file. [Apple’s ZIP instructions](https://support.apple.com/guide/mac-help/zip-and-unzip-files-and-folders-on-mac-mchlp2528/mac)
   - **Linux.** In your file manager, right-click the ZIP file and look for **Extract Here** or a similar extract option. [Example for the GNOME desktop](https://documentation.suse.com/sled/15-SP7/pdf/book-gnome-user_en.pdf#page=37)

5. Open the extracted `python-course-foundations-main` folder. If you see another folder with the same name inside it, open that folder too. Then [check your copy](#check-your-copy-and-start-the-first-lesson).

### Optional Git clone

If you already use **Git**, cloning is another way to get the course files. Git is a tool that keeps a record of changes to project files. To **clone** a repository means to copy its files and Git history onto your computer, with a connection you can use to get updates later.

A **terminal** is a window where you type a **command**, an instruction for your computer. The clone command has three parts separated by spaces. `git` starts Git, `clone` tells it to make a copy, and the web address starting with `https://` tells it which repository to copy.

1. Open a terminal and switch to the folder where you want the course folder to appear. For example, if the terminal is in **Documents**, Git will create the course folder inside **Documents**.
2. Paste the command below and press Enter or Return. [GitHub’s clone instructions](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)

   ```text
   git clone https://github.com/atascension/python-course-foundations.git
   ```

3. Look for a message that begins with `Cloning into 'python-course-foundations'`. When the command finishes, open the new `python-course-foundations` folder in your file manager.

### Check your copy and start the first lesson

Look for the folders `00_start_here`, `01_what_is_python`, and `02_install_python`. Open `01_what_is_python` and find `lesson.md`.

You can also open [start_here.py](start_here.py) in your local `00_start_here` folder. The comment you just saw is the entire file.

## Common Use Cases

- Download the ZIP when you want the course files and only have a web browser handy.
- Clone the repository when you already use Git and want to get updates later.
- Open your local copy when you want to work through an example again and save your own edits.

Continue to [What is Python?](../01_what_is_python/lesson.md).
