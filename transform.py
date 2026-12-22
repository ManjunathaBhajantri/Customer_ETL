import logging
def transform_customers(customers):
    if customers is None:
        logging.error("Transformation IS Failed.")
        return None
    else:
        seen_ids = set()
        valid_customers = []
        rejected_customers = []
        standardize_city = {
            "bengaluru" : "Bengaluru",
            "bangalore" : "Bengaluru",
            "mysuru" : "Mysuru",
            "mysore" : "Mysuru",
            "mumbai" : "Mumbai",
            "delhi" : "Delhi"
        }
        for customer in customers:
            reason = []
            customer_id,customer_name,city,sales_amount,modified_date = customer
            if customer_name is not None:
                customer_name = customer_name.strip().title()
            if city is not None:
                city = city.strip().lower()
            clean_city = standardize_city.get(city)
            invalid_sales = False
            try:
                sales_amount = float(sales_amount)
            except (ValueError,TypeError):
                invalid_sales = True
                reason.append("Sales Is Not A Numeric Value")
            if customer_id <= 0:
                reason.append("Invalid Customer_id")
            if customer_id in seen_ids:
                reason.append("Duplicate Customer_id")
            else:
                seen_ids.add(customer_id)
            if customer_name is None or customer_name.strip() == "" :
                reason.append("Missing Customer Name")
            if clean_city is None or clean_city == "":
                reason.append("Missing City")
            if not invalid_sales and sales_amount < 0:
               reason.append("Negative Sales")

            if reason:
                rejected_customers.append({
                    "records" : customer,
                    "reason" : reason
                })
            else:
                valid_customers.append({
                    "customer_id" : customer_id,
                    "customer_name" : customer_name,
                    "city" : clean_city,
                    "sales_amount" : sales_amount,
                    "modified_date" : modified_date
                })
        return valid_customers,rejected_customers
        

        