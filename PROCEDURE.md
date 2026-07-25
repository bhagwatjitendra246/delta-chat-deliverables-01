# Procedure

## Objective

Compare engineering documents, detect meaningful differences, and answer user questions using grounded information.

## Workflow

1.  Install dependencies
    
    -   `pip install -r requirements.txt`
2.  Place input PDFs in the expected input folder.
    
3.  Run the application
    
    -   `python main.py`
4.  The system:
    
    -   Loads PDFs
    -   Extracts text using PyMuPDF
    -   Converts content into a canonical model
    -   Compares extracted attributes
    -   Generates Markdown and JSON reports
5.  Review generated reports in the `outputs` directory.
    
6.  Run evaluation
    
    -   `python -m eval.run_eval`
7.  Execute tests
    
    -   `python -m pytest -q`