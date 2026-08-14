from services.trip_service import (
    get_trip_category,
    get_travel_season,
    calculate_daily_budget,
    get_place_recommendations,
)


def print_trip_summary(destination, country, days, budget, currency, travel_month):
    """
    Prints a formatted trip summary with AI-powered recommendations.
    """
    category    = get_trip_category(budget)
    season      = get_travel_season(travel_month)
    daily_budget = calculate_daily_budget(budget, days)
    places      = get_place_recommendations(destination)

    print("\n==================================")
    print("           KelanaAI               ")
    print("==================================")
    print(f"Destination  : {destination}")
    print(f"Country      : {country}")
    print(f"Days         : {days}")
    print(f"Budget       : {budget:,.2f} {currency}")
    print(f"Category     : {category}")
    print(f"Daily Budget : {daily_budget:,.2f} {currency}/Day")
    print(f"Travel Month : {travel_month}")
    print(f"Season       : {season}")

    print("\nRecommended Places")
    for place in places:
        print(f"  - {place}")

    print("==================================\n")


def main():
    print("\nWelcome to KelanaAI - Your Smart Travel Planner!")
    print("-------------------------------------------------")

    destination  = input("Enter destination     : ").strip()
    country      = input("Enter country         : ").strip()
    days         = int(input("Enter number of days  : ").strip())
    budget       = float(input("Enter budget          : ").strip())
    currency     = input("Enter currency (e.g. USD, IDR) : ").strip().upper()
    travel_month = input("Enter travel month    : ").strip()

    print_trip_summary(destination, country, days, budget, currency, travel_month)


if __name__ == "__main__":
    main()
