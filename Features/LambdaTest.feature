Feature: Lambdatest

    Background:
        Given Open Amazon
    
    Scenario: iPhone
        When I search for "iPhone 16"
        Then Add the product "iPhone 16 128 GB: 5G Mobile Phone with Camera Control, A18 Chip and a Big Boost in Battery Life. Works with AirPods; Black" to cart
        And Open cart
        And Print price of product "iPhone 16"
    
    Scenario: Galaxy
        When I search for "Galaxy Z Fold7"
        Then Add the product "Samsung Galaxy Z Fold7 5G Smartphone with Galaxy AI (Blue Shadow, 12GB RAM, 256GB Storage), Ultra Sleek Design with 200MP Camera, Powerful Snapdragon 8 Elite, Google Gemini" to cart
        And Open cart
        And Print price of product "Galaxy Z Fold7"