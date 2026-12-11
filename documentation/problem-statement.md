
# RescueBite – Surplus Food Ordering and Delivery Platform

## Problem Statement

Restaurants often have unsold food at the end of the day, leading to unnecessary food wastage and financial losses. At the same time, many customers look for affordable and budget-friendly meals. RescueBite aims to solve this problem by providing a food delivery application that allows restaurants to list their surplus food items at discounted prices. Customers can purchase these affordable meals, helping restaurants reduce food wastage while making food more accessible.

## Target Users

- **Customer:** Browses discounted surplus food items, places orders, makes payments, and tracks deliveries.
- **Restaurant:** Lists available surplus food items, sets discounted prices, manages quantities, and updates order status.
- **Delivery Partner:** Views assigned orders, collects food from restaurants, and delivers it to customers.
- **Administrator:** Manages users, restaurants, food listings, orders, and overall platform activities.

## Eight Application Features

1. **User Registration and Login** – Allows customers, restaurants, delivery partners, and administrators to register and log in with role-based access.

2. **Restaurant Management** – Allows restaurants to create profiles and manage their information on the platform.

3. **Surplus Food Listing** – Enables restaurants to list their unsold food items with descriptions, images, quantities, and availability.

4. **Discounted Pricing** – Allows restaurants to offer surplus food at reduced prices to attract customers.

5. **Food Browsing and Search** – Enables customers to discover available surplus food items and filter them based on price, restaurant, and availability.

6. **Order Placement and Payment** – Allows customers to add food items to their cart, place orders, and complete payments.

7. **Order and Delivery Tracking** – Enables customers to track their orders while delivery partners update pickup and delivery status.

8. **Admin Dashboard** – Allows administrators to manage users, restaurants, food listings, orders, and platform activities.

## Proposed Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | React.js | Builds the user interface for customers, restaurants, delivery partners, and administrators. |
| Backend | Node.js and Express.js | Handles APIs, business logic, authentication, and order management. |
| Database | MongoDB | Stores user accounts, restaurant details, surplus food listings, orders, and delivery information. |

## Basic Application Workflow

1. A restaurant registers and logs into the platform.
2. The restaurant lists its available surplus food items with discounted prices and quantities.
3. Customers browse available discounted food items and select their preferred meals.
4. Customers place orders and complete the payment process.
5. The restaurant receives the order and prepares the food for pickup.
6. A delivery partner collects the order and delivers it to the customer.
7. The administrator oversees users, restaurants, food listings, and orders through the admin dashboard.
