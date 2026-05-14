#Lesedi Lebopa 
#u26813612
import time

start_time = time.time()

class UI:
    #store the controller in the system 
    def __init__(self, submissionController): 
        self.submissionController = submissionController

    def submitResearchOutput(self, data):
        #sends request to controller
        self.submissionController.submit(data)


class SubmissionController:
    #Interacts with systems components 
    def __init__(self,validator,database,reviewerManager,evaluationManager,notificationService):

        self.validator = validator
        self.database = database
        self.reviewerManager = reviewerManager
        self.evaluationManager = evaluationManager
        self.notificationService = notificationService

    def submit(self, data):

        #Validates submission format 
        validationOutcome = self.validator.validateFormat(data)

        #validation condition (invalid)
        if validationOutcome == "invalid":

            print("Error: Invalid submission")

            return

        self.database.saveSubmission(data)

        criteria = data

        filteredReviewers = self.reviewerManager.getEligibleReviewers(criteria)
        
        #assigned reviewers loop
        for assignedReviewer in filteredReviewers:
             assignedReviewer.notifyAssignment()

             acceptance = assignedReviewer.acceptAssignment()

             if acceptance:
              assignedReviewer.assignReview()

        self.evaluationManager.startEvaluation(filteredReviewers)


class Validator:

    def validateFormat(self, data):
    #validation conditions
        if data:

            return "valid"

        return "invalid"


class Database:

    def saveSubmission(self, data):

        print("Submission saved ")
        
    #removed the redundant fetchReviewers() call to simplify the reviewer retrieval process.
    def findEligibleReviewers(self, criteria):

        return [Reviewer(),Reviewer(),Reviewer()]
    
    def saveScore(self, score):

        print("Score saved")
        



class ReviewerManager:
       
    def __init__(self, database):

        self.database = database

    def getEligibleReviewers(self, criteria):
        
        eligibleReviewers = self.database.findEligibleReviewers(criteria)
        
        return eligibleReviewers


class Reviewer:

    def notifyAssignment(self):

        print("Reviewer notified")

    def acceptAssignment(self):

        print("Assignment accepted")

        return True
   
    def assignReview(self):
        print("Reviewer assigned")

    def submitScore(self):

        print("Score submitted")

        return 0

    

class EvaluationManager:
    def __init__(self, notificationService, database):

        self.notificationService = notificationService

        self.database = database

    def startEvaluation(self, reviewers):
        
        print("Evaluation started")
        scores = []

        for reviewer in reviewers:
            score = reviewer.submitScore()

        self.receiveScore(score)

        scores.append(score)

        self.processEvaluation(scores) #final evalution

    def receiveScore(self, score):

        self.database.saveScore(score)
        
       

    def processEvaluation(self, scores):
        average = sum(scores) / len(scores)
    # added conditions for acceptance, rejection and revision outcomes to make decision logic clearer.
        if average >= 0.75:
            self.notificationService.notifyAcceptance()

        elif average < 0.5:
            self.notificationService.notifyRejection()

        else:
            self.notificationService.notifyRevision()

class NotificationService:
    def notifyAcceptance(self):
        print("Paper accepted")

        self.sendNotification()
        

    def notifyRejection(self):
        print("Paper rejected")

        self.sendNotification()

    def notifyRevision(self):
        print("Revision requested")

        self.sendNotification()

    def sendNotification(self):
        print("Notification sent")

for i in range(1000000):
    pass
end_time = time.time()

print("Execution time:", end_time - start_time, "seconds")