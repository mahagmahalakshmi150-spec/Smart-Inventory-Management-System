# Smart Inventory and Sales Management System

A web-based inventory and sales management application developed using **Python, Flask, MySQL, HTML, and CSS**.

## Project Overview

The Smart Inventory and Sales Management System is designed to simplify and manage daily inventory operations. It helps users maintain product details, manage suppliers, record purchases and sales, and monitor stock availability through a centralized web application.

The system aims to reduce manual record-keeping, improve inventory accuracy, and make business operations more efficient.

## Features

- **Dashboard:** View a summary of inventory and sales information.
- **Product Management:** Add, view, and manage product details.
- **Category Management:** Organize products into different categories.
- **Supplier Management:** Maintain supplier information.
- **Purchase Management:** Record product purchases.
- **Sales Management:** Record sales transactions.
- **Stock Management:** Maintain inventory records.
- **Reports:** View sales and inventory reports.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database management |
| HTML | Web page structure |
| CSS | Web page styling |
| mysql-connector-python | Python–MySQL connectivity |

## Project Structure

```text
Smart-Inventory-Management-System/
│
├── app.py
├── requirements.txt
├── schema.sql
├── README.md
├── .gitignore
│
├── static/
│   └── style.css
│
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── products.html
    ├── categories.html
    ├── suppliers.html
    ├── purchases.html
    ├── sales.html
    └── reports.html
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mahagmahalakshmi150-spec/Smart-Inventory-Management-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart-Inventory-Management-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Set Up the MySQL Database

- Open MySQL Workbench.
- Create a database named `smart_inventory`.
- Execute the SQL commands provided in `schema.sql`.

### 7. Configure Database Password

Set your MySQL password as an environment variable.

**Windows PowerShell:**

```powershell
$env:MYSQL_PASSWORD = "your_mysql_password"
```

Replace the placeholder with your own local MySQL password. Do not publish your actual password.

### 8. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Future Enhancements

- User authentication and role-based access.
- Low-stock notifications.
- Advanced sales analytics.
- Export reports to PDF or Excel.
- Online deployment.

## Author

**BCA Final Year Project**

## License

This project is developed for academic and educational purposes.