def extract_raw_data(results: dict) -> dict:
        """Extract the relevant fields from the SerpApi response.

        Retains selected search metadata, search parameters, flight
        itineraries, and price insights while discarding unnecessary
        fields from the original response.

        Returns the extracted flight search data.
        """

        extracted_results = {
                "search_metadata": {
                        "id": results["search_metadata"].get("id"),
                        "status": results["search_metadata"].get("status"),
                        "created_at": results["search_metadata"].get("created_at"),
                        "total_time_taken": results["search_metadata"].get("total_time_taken")
                },
                "search_parameters": results.get("search_parameters", {}),
                "best_flights": [],
                "other_flights": [],
                "price_insights": {
                        "lowest_price": results.get("price_insights", {}).get("lowest_price"),
                        "price_level": results.get("price_insights", {}).get("price_level"),
                        "typical_price_range": results.get("price_insights", {}).get("typical_price_range")
                }
        }

        fields_to_keep = [
                "departure_airport",
                "arrival_airport",
                "duration",
                "airplane",
                "airline",
                "travel_class",
                "flight_number",
                "ticket_also_sold_by",
                "overnight"
        ]

        itinerary_fields = [
                "total_duration",
                "carbon_emissions",
                "price",
                "type"
        ]

        for group in ["best_flights", "other_flights"]:
                for itinerary in results.get(group, []):
                        extracted_itinerary = {
                                "flights": [],
                                "layovers": itinerary.get("layovers", [])
                        }

                        for field in itinerary_fields:
                                if field in itinerary:
                                        extracted_itinerary[field] = itinerary[field]

                        for flight in itinerary.get("flights", []):
                                extracted_flight = {
                                        field: flight[field]
                                        for field in fields_to_keep
                                        if field in flight
                                }

                                extracted_itinerary["flights"].append(extracted_flight)

                        extracted_results[group].append(extracted_itinerary)

        return extracted_results