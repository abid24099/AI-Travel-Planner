def calculate_budget(

    travelers,

    days,

    hotel_per_night,

    food_per_person,

    transport,

    activities,

    miscellaneous,

    user_budget

):

    hotel_cost = hotel_per_night * days

    food_cost = food_per_person * travelers * days

    total_cost = (

        hotel_cost +

        food_cost +

        transport +

        activities +

        miscellaneous

    )


    remaining_budget = user_budget - total_cost


    if total_cost > user_budget:

        status = "Over Budget"

    else:

        status = "Within Budget"


    budget = {

        "hotel_cost": hotel_cost,

        "food_cost": food_cost,

        "transport_cost": transport,

        "activities_cost": activities,

        "miscellaneous_cost": miscellaneous,

        "total_cost": total_cost,

        "user_budget": user_budget,

        "remaining_budget": remaining_budget,

        "status": status

    }


    return budget