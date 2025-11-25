import requests
from config import access_token
from datetime import datetime, timedelta, timezone
from printPaths import printPaths
from fetcheBayOrders import get_eBayOrders
import pandas as pd
import json

end_date = datetime.now(timezone.utc)
start_date = end_date - timedelta(days=30)



formatted_date = "%Y-%m-%dT%H:%M:%S.000Z"

str_end_date = end_date.strftime(formatted_date)
str_start_date = start_date.strftime(formatted_date)



url = "https://api.ebay.com/sell/fulfillment/v1/order?"
f"filter=creationdate:[{str_start_date}..{str_end_date}]"


headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}

get_orders = []

response = requests.get(url, headers=headers)

data = response.json()


#Prints All Paths to search for the data you want 
printPaths(data)

#Prints JSON File If Needed

# with open("eBayOrders.json", "w") as f:
#     json.dump(data, f, indent=3)




paths = [
"orders.legacyOrderId",
"orders.lastModifiedDate",
"orders.buyer.username",
"orders.buyer.buyerRegistrationAddress.contactAddress.countryCode",
"orders.lineItems.title",
"orders.lineItems.sku",
"orders.totalFeeBasisAmount.value",
"orders.totalMarketplaceFee.value",
"orders.lineItems.lineItemCost.value",
"orders.lineItems.deliveryCost.shippingCost.value"
]



rows = []

# for orders in data:
#     row = {}
#     for path in paths:
#         column = path.replace("orders.", "", 1)
#         order = get_eBayOrders(data, path)
#         row[path] = order
#         rows.append(row)
#         if isinstance(order, list):
#             if len(order) == 1:
#                 order = order[0]
#             else:
#                 order = ",".join(map(str, order))
#         row[path] = order

## Let's review this code and see what went wrong



def export_orders_to_csv(data, paths, filename="orders.csv"):
    orders = data.get("orders", [])
    if not orders:
        print("No orders found")
        return

    rows = []

    for order in orders:
        row = {}

        for path in paths:
            clean_path = path.replace("orders.", "", 1)
            value = get_eBayOrders(order, clean_path)

            # Convert to readable time format if it's the lastModifiedDate
            if "lastModifiedDate" in clean_path and isinstance(value, str):
                try:
                    # Parse ISO format like '2025-10-30T11:24:13.000Z'
                    dt = datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ")
                    value = dt.strftime("%Y-%m-%d %H:%M:%S")
                except ValueError:
                    # Fallback for slightly different formats (e.g. missing milliseconds)
                    try:
                        dt = datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
                        value = dt.strftime("%Y-%m-%d %H:%M:%S")
                    except:
                        pass

            if isinstance(value, list):
                if len(value) == 1:
                    value = value[0]
                else:
                    value = ",".join(map(str, value))
            row[clean_path] = value

        rows.append(row)
        if "lastModifiedDate" in clean_path and isinstance(value, str):
            value = value.split("T")[0]  # Keeps only YYYY-MM-DD

    df = pd.DataFrame(rows)
    df.to_csv(filename, index=False)
    print(f"Exported {len(df)} orders to '{filename}'")

export_orders_to_csv(data, paths, "orders.csv")







