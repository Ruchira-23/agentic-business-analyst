import csv
from activity import log_activity  # NEW

revenue_cache = {}

def get_revenue(month: str, dept: str) -> dict:
    """
    Retrieve revenue for a given month and department
    from the business_data.csv dataset.

    Args:
        month: Month name, such as June or July.
        dept: Department name, such as Home Care or Rehab.

    Returns:
        A dictionary containing status, requested month,
        department, and revenue. Includes an explanatory
        message when no matching record exists.
    """

    print(f"🔧 TOOL EXECUTED: get_revenue(month={month}, dept={dept})")

    cache_key = (month, dept)

    if cache_key in revenue_cache:
        print("CACHE HIT")

        # NEW: Record execution when data is retrieved from cache.
        log_activity(
            tool_name="get_revenue",
            inputs={
                "month": month,
                "department": dept,
                "source": "cache"
            },
            result=revenue_cache[cache_key]
        )

        return revenue_cache[cache_key]

    with open('business_data.csv', mode='r') as file:
        csv_reader = csv.DictReader(file)

        for data in csv_reader:
            if month == data['month'] and dept == data['department']:

                result = {
                    "status": "success",
                    "revenue": int(data['revenue']),
                    "month": month,
                    "department": dept
                }

                revenue_cache[cache_key] = result

                # NEW: Record successful retrieval from CSV.
                log_activity(
                    tool_name="get_revenue",
                    inputs={
                        "month": month,
                        "department": dept,
                        "source": "csv"
                    },
                    result=result
                )

                return result

        result = {
            "status": "not_found",
            "month": month,
            "department": dept,
            "revenue": None,
            "message": "No matching revenue record found."
        }

        revenue_cache[cache_key] = result

        # NEW: Record unsuccessful retrieval from CSV.
        log_activity(
            tool_name="get_revenue",
            inputs={
                "month": month,
                "department": dept,
                "source": "csv"
            },
            result=result
        )

        return result