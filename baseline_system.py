#Lesedi Lebopa 
#u26813612
import time

start_time = time.time()

class UI:

    def __init__(self, submissionController): #store the controller in the system 
        self.submissionController = submissionController

    def submitResearchOutput(self, data):
        self.submissionController.submit(data)#sends request to controller


class SubmissionController:
      #Interacts with systems components 
    def __init__(
        self,
        validator,
        database,
        reviewerManager,
        evaluationManager,
        notificationService):

        self.validator = validator
        self.database = database
        self.reviewerManager = reviewerManager
        self.evaluationManager = evaluationManager
        self.notificationService = notificationService

    def submit(self, data):
        validationOutcome = self.validator.validateFormat(data)
        #validation condition (invalid)
        if validationOutcome == "invalid":
            print("Error: Invalid submission")

            return

        self.database.saveSubmission(data)

        #ask for available reviewers 
        reviewerList = self.reviewerManager.getAvailableReviewers()

        # filtering out all reviewers with conflict 
        filteredReviewers = self.reviewerManager.filterConflicts(reviewerList)

        # remove overloaded reviewers
        filteredReviewers = self.reviewerManager.checkWorkload(filteredReviewers)
        
        #assigned reviewers loop
        for assignedReviewer in filteredReviewers:
            assignedReviewer.assignReview()

class Validator:

    def validateFormat(self, data):
    #validation conditions
        if data:

            return "valid"

        return "invalid"


class Database:

    def saveSubmission(self, data):
        print("Submission saved ")
        
       

    def fetchReviewers(self):
         
         reviewerList=( [Reviewer (), Reviewer(), Reviewer()])

         return reviewerList
    
    def saveScore(self, score):
        pass



class ReviewerManager:
       
    def __init__(self, database):

        self.database = database

    def getAvailableReviewers(self):

       #requesting the reviewers list from system's database 
        reviewerList = self.database.fetchReviewers()

        return reviewerList
    
    def filterConflicts(self, reviewerList):

     return reviewerList


    def checkWorkload(self, reviewerList):

     return reviewerList


class Reviewer:
   
    def assignReview(self):
        print("Reviewer assigned")

    def submitScore(self):

        print("Score submitted")
    

class EvaluationManager:
    def startEvaluation(self):
        print("Evaluation started")

    def receiveScore(self, score):
        db = Database()
        db.saveScore(score)

        self.calculateAverage()

    def calculateAverage(self):
        self.checkConsensus()
    
    def checkConsensus(self):
        self.applyRules()
    
    def applyRules(self):
        result = "accepted"

        notification = NotificationService()

        if result == "accepted":
            notification.notifyAcceptance()
        elif result == "rejected":
            notification.notifyRejection()
        else:
            notification.notifyRevision()

        notification.sendNotification()

class NotificationService:
    def notifyAcceptance(self):
        pass

    def notifyRejection(self):
        pass

    def notifyRevision(self):
        pass

    def sendNotification(self):
        print("Notification sent")

for i in range(1000000):
    pass
end_time = time.time()

print("Execution time:", end_time - start_time, "seconds")