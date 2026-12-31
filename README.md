# Safe Workspace Recovery Agent

## Project Overview

Safe Workspace Recovery Agent is an AI-based application that identifies rebuildable files, recommends safe cleanup actions and provides reversible file recovery within a controlled workspace.

This project is developed for the Introduction to Artificial Intelligence semester project at the University of Management and Technology (UMT).

## Problem Statement

Unnecessary temporary files, cache files and generated build files can occupy storage space. Removing files manually may result in accidental loss of important data. This project addresses this problem through intelligent file classification and recovery recommendations.

## Objectives

- Identify temporary and rebuildable files.
- Protect important files from accidental removal.
- Prioritize cleanup recommendations.
- Require user approval before moving files.
- Provide quarantine and restoration functionality.
- Evaluate agent performance against a baseline.

## Key Features

- Automatic workspace scanning
- Rule-based file classification
- Intelligent recovery recommendations
- Utility-based decision making
- User approval mechanism
- Safe file quarantine
- File restoration
- Activity logging
- Automated safety testing
- Performance evaluation

## Artificial Intelligence Concepts

### 1. Intelligent Agents and PEAS

The agent observes the workspace, identifies file properties and recommends appropriate recovery actions.

### 2. Logic and Knowledge Representation

Logical rules classify files and protect important documents from unsafe operations.

### 3. Utility-Based Decision Making

The agent evaluates potential storage benefits and rebuilding effort to select suitable recovery options.

## Technologies Used

- Python
- Google Colab
- Pandas
- SQLite
- Pathlib
- Hashlib

## Installation and Execution

1. Download SafeRecovery.ipynb from this repository.
2. Open Google Colab.
3. Upload the notebook.
4. Select Runtime and click Run all.
5. Review the generated workspace and recommendations.
6. Test quarantine and restoration using the approval fields.

## Evaluation

The project compares an extension-based baseline with an intelligent rule-based agent using the following metrics.

- Classification accuracy
- Precision
- Recall
- False positive rate
- Unsafe action prevention

## Safety Measures

- Controlled synthetic workspace
- Explicit user approval
- File integrity verification
- Protection against unsafe paths
- Reversible quarantine operations
- Prevention of accidental overwriting

## Limitations

The current implementation operates within a synthetic testing environment. Quarantine moves files without freeing physical disk space. Storage savings are estimated, and the activity history is limited to the current runtime session.

## Course Information

- University: University of Management and Technology
- Department: School of Artificial Intelligence
- Course: Introduction to Artificial Intelligence
- Semester: 5th
- Project Code: A02
- Instructor: Maryam Afzal
