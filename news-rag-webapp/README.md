# End-to-End News Scraping & RAG-Webapp Application

This project implements an end-to-end news scraping and Retrieval-Augmented Generation (RAG) web application. The application scrapes news articles from various sources, processes the data, and allows users to interact with the latest news through a web interface.

## Project Structure

```
news-rag-webapp
├── backend
│   ├── app
│   │   ├── api
│   │   │   └── endpoints.py
│   │   ├── core
│   │   │   ├── config.py
│   │   │   └── rag_pipeline.py
│   │   ├── services
│   │   │   ├── llm_service.py
│   │   │   └── vector_db_service.py
│   │   └── main.py
│   └── requirements.txt
├── scraper
│   ├── scripts
│   │   ├── news_scraper.py
│   │   └── data_processor.py
│   └── requirements.txt
├── frontend
│   ├── public
│   │   └── index.html
│   ├── src
│   │   ├── components
│   │   │   ├── Chat.js
│   │   │   └── InputBar.js
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
└── README.md
```

## Features

- **News Scraping**: Automatically scrapes articles from multiple news websites.
- **Data Processing**: Cleans and transforms the scraped data for storage and retrieval.
- **RAG Integration**: Combines scraped data with a language model to provide context-aware answers to user queries.
- **User Interface**: A responsive web application that allows users to interact with the news data.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd news-rag-webapp
   ```

2. Set up the backend:
   - Navigate to the `backend` directory and install the required packages:
     ```
     cd backend
     pip install -r requirements.txt
     ```

3. Set up the scraper:
   - Navigate to the `scraper` directory and install the required packages:
     ```
     cd scraper
     pip install -r requirements.txt
     ```

4. Set up the frontend:
   - Navigate to the `frontend` directory and install the required packages:
     ```
     cd frontend
     npm install
     ```

## Usage

1. Start the backend server:
   ```
   cd backend
   python app/main.py
   ```

2. Run the scraper to fetch the latest news articles:
   ```
   cd scraper/scripts
   python news_scraper.py
   ```

3. Start the frontend application:
   ```
   cd frontend
   npm start
   ```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features.

## License

This project is licensed under the MIT License. See the LICENSE file for details.