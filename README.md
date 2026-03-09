# 🚀 APIs to Warehouses with dlt

This repository contains my implementation of the **"From APIs to Warehouses" workshop**, where I built a complete **data ingestion pipeline** that extracts data from a REST API and loads it into an analytical database using **dlt (data load tool)**.

The goal of this project is to demonstrate how to build a **modern data ingestion workflow** using Python and open-source data engineering tools.

---

# 🧠 Project Overview

In this project I implemented a pipeline that:

1. Extracts data from a REST API
2. Normalizes and structures the data
3. Loads the data into a local analytical database
4. Creates a reproducible data ingestion workflow

The pipeline uses **dlt**, a Python library that simplifies loading data from APIs and other sources into analytics destinations by automatically handling schema inference, normalization, and loading. :contentReference[oaicite:3]{index=3}

---

# 🏗️ Architecture

The pipeline follows a simple **EL (Extract → Load)** pattern:
