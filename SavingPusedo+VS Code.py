#Simple Savings Goal System

savings_goals = {}

def set_savings_goal(user_id, target_amount, target_date):
    goal_id = len(savings_goals) + 1
    savings_goals[goal_id] = {
        "user_id":user_id,
        "target_amount":target_amount,
        "target_date":target_date,
        "current_amount_saved":0,
        "status":"NOT_STARTED"
    }
    return goal_id


def update_savings_progress(goal_id, amount_saved):

    goal = savings_goals[goal_id]

    goal["current_amount_saved"] = goal["current_amount_saved"] + amount_saved
    
    if goal["current_amount_saved"] >= goal["target_amount"]:
        goal["status"] = "ACHIEVED"
    else:
        goal["status"] = "IN_PROGRESS"

    return goal


def get_savings_goal_status(goal_id):

    return savings_goals[goal_id]



goal_id = set_savings_goal("user123", 1000, "2026-12-31")

update_savings_progress(goal_id, 300)

print(get_savings_goal_status(goal_id))



#pseudo code for function onw which was create savings goal Function setSavingsGoal(userId, targetAmount, targetDate)

   # goalId = length of savingsGoals + 1

    #Create a new goal with:
       # targetAmount
       # targetDate
        #currentAmountSaved = 0
        #status = "NOT_STARTED"

    #Store goal in savingsGoals using goalId

    #Return goalId
  #now we move on to function 2 updateSavingsProgress(goalId, amountSaved)Function updateSavingsProgress(goalId, amountSaved)

   # Retrieve goal from savingsGoals using goalId

   # currentAmountSaved = currentAmountSaved + amountSaved

   # If currentAmountSaved is greater than or equal to targetAmount
        #Set status = "ACHIEVED"
  #  Else
    #    Set status = "IN_PROGRESS"

   # Return updated goal
#And finally function 3 getSavingsGoalStatus
#Function getSavingsGoalStatus(goalId)

   # Retrieve goal from savingsGoals using goalId

   # Return goal
