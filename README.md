# WasteLess 🍎
### An AI-Powered Smart Food Inventory System for Reducing Household Food Waste

WasteLess is an AI-powered food inventory management system designed to help households reduce food waste through intelligent food classification, freshness detection, shelf-life estimation, and waste-risk prediction.

The system combines deep learning, machine learning, food storage reference data, and recipe recommendations to help users manage their food inventory and make better use of available ingredients.

## 🌟 Features

- **Food Image Classification:** Identifies food items from uploaded images using a deep learning model.
- **Freshness Detection:** Classifies supported produce as fresh or rotten.
- **Shelf-Life Estimation:** Estimates food storage duration using reference data from USDA FoodKeeper.
- **Waste-Risk Prediction:** Predicts the likelihood of food items becoming waste based on relevant inventory information.
- **Smart Inventory Management:** Stores food items, quantities, freshness information, and estimated expiry dates.
- **Recipe Recommendations:** Suggests recipes based on available ingredients.
- **Analytics Dashboard:** Provides insights into food inventory and potential waste.
- **User Authentication:** Supports user accounts and personalized inventory management.

## 🧠 Machine Learning Models

WasteLess uses multiple models and intelligent components to support its food management workflow.

### 1. Food Classification – MobileNetV2

A transfer-learning-based image classification model built using MobileNetV2.

- Trained to recognize 43 food categories.
- Uses the Grocery Store Dataset.
- Provides top-3 classification predictions.
- Helps identify food items from uploaded images.

### 2. Freshness Classification

A freshness detection model trained to distinguish between fresh and rotten produce.

- Supports 9 produce types.
- Uses image-based classification.
- Helps determine the condition of supported food items.

### 3. Shelf-Life Estimation

Shelf-life estimation uses food storage reference information from USDA FoodKeeper.

- Covers 45 food categories.
- Supports 3 storage types.
- Includes 115 storage-duration values.
- Helps estimate the remaining usability period of food items.

### 4. Food Waste-Risk Prediction

A Histogram Gradient Boosting model is used to estimate food waste risk.

The model helps identify food items that may require attention based on relevant inventory and freshness information.

### 5. Recipe Recommendation System

A rule-based recommendation component suggests recipes using ingredients available in the user's inventory.

- Uses a collection of 33 recipes.
- Matches available ingredients with recipe requirements.
- Helps users utilize food before it goes to waste.

## 🔄 System Workflow

1. The user uploads an image of a food item.
2. The image is validated and processed.
3. The food classification model identifies the item.
4. The freshness model evaluates supported produce.
5. Shelf-life information is retrieved from the food storage reference data.
6. The waste-risk model estimates the item's risk.
7. The food item is saved to the inventory.
8. Suitable recipes are recommended based on available ingredients.

The system also applies a freshness-based override for items classified as rotten with a confidence score of 0.85 or higher.

## 🏗️ System Architecture

WasteLess follows a layered architecture:

| Layer | Description |
|---|---|
| Presentation Layer | User interface built with HTML, CSS, JavaScript, and Jinja2 |
| Application Layer | Flask backend handling authentication, inventory, recipes, analytics, and APIs |
| Intelligence Layer | Food classification, freshness detection, shelf-life estimation, and waste-risk prediction |
| Data Layer | Database, food reference data, images, recipes, and saved ML models |

## 🛠️ Tech Stack

**Frontend**
- HTML
- CSS
- JavaScript
- Jinja2

**Backend**
- Python
- Flask

**Machine Learning & Deep Learning**
- TensorFlow / Keras
- Scikit-learn
- MobileNetV2
- Histogram Gradient Boosting

**Data Processing**
- Pandas
- NumPy

**Database**
- SQLite / MySQL

**Data Sources**
- Grocery Store Dataset
- Fresh and Rotten Food Dataset
- USDA FoodKeeper reference data

## 📊 Datasets

### Grocery Store Dataset
Used for food image classification.

- 5,421 images
- 81 products
- 43 food categories

### Fresh and Rotten Food Dataset
Used for freshness classification.

- Approximately 30,357 images
- 9 produce types
- Fresh and rotten food samples

### USDA FoodKeeper
Used as a reference for food storage and shelf-life estimation.

## 🎯 Project Objectives

- Reduce household food waste through intelligent inventory management.
- Help users identify food items and monitor freshness.
- Provide useful shelf-life estimates based on storage information.
- Identify food items that may be at risk of being wasted.
- Encourage efficient ingredient utilization through recipe recommendations.

## 🚀 Future Improvements

- Improve food classification accuracy across more food categories.
- Support more food types and storage conditions.
- Enhance waste-risk prediction with additional inventory features.
- Integrate personalized recipe recommendations.
- Add notifications for food items approaching their estimated expiry dates.
- Improve inventory analytics and waste-reduction tracking.

## ⚠️ Disclaimer

Food classification, freshness detection, and shelf-life values are estimates intended to support food inventory management. They should not be treated as definitive food-safety assessments. Always follow appropriate food safety and storage guidelines.

## 📌 Conclusion

WasteLess demonstrates how artificial intelligence and machine learning can be applied to everyday food management. By combining food recognition, freshness analysis, shelf-life reference data, waste-risk prediction, and recipe recommendations, the system aims to promote smarter food consumption and reduce avoidable household food waste.
