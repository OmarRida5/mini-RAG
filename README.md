# mini-RAG
A mini-RAG (Retrieval-Augmented Generation) application that utilizes foundation models to answer document-specific user questions. Built to enhance my understanding of the technique. Credits to Eng. Abu Bakr Soliman for the guidance.

## Requirements

- Python >= 3.8

#### Install Python using MiniConda 

1) Download and install MiniConda from ([here](https://www.anaconda.com/docs/getting-started/installation))

2) Create a new environment using the following command:
```bash
$ conda create -n mini-rag
```

3) Activate the environment:
```bash 
$ conda activate mini-rag
```

## Installation 

### Install the required packages

```bash
$ pip install -r requirements.txt
```
### Setup the environment variables
Copy the trackable .env.example file into another one named .env that is untracked by .gitignore

```bash
$ c .env.example .env
```
Set your environment variables in the `.env` file. Like the `OPENAI_API_KEY` value.
