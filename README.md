# Regex Data Extraction Project

## Overview
This project extracts structured data from raw text using Python regex patterns. 
It handles realistic data variations, masks sensitive information, and outputs JSON.

## Features
- Extracts emails, URLs, phone numbers, hashtags, credit cards, currency, times, and HTML tags.
- Masks sensitive information (emails and credit cards).
- Produces structured JSON output for easy use.

## Usage
1. Place your text input in the `sample_inputs/` folder.
2. Run the program via command line:
python regex_extractor.py sample_inputs/input1.txt
