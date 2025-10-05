class pods(object):
    def logData(self):
        with open("pods.txt") as pods1:
            runningPods =[]
            crashedPods = []
            restartedMoreThanOnce = []
            for line in pods1:
                parts = line.split()
                if parts[2] == "Running":
                    runningPods.append(parts[0])
                if parts[2] == "CrashLoopBackOff":
                    crashedPods.append(parts[0])
                if parts[3] > 1:
                    restartedMoreThanOnce.append(parts[0])
            print ("Running pods: ")
            for i in range (len(runningPods)):
                print (runningPods[i] + " ")
            print ("Crashed pods: ")
            for i in range (len(crashedPods)):
                print (crashedPods[i] + " ")
            print("restarted more than once: ")
            for i in range (len(restartedMoreThanOnce)):
                print (restartedMoreThanOnce[i] + " ")

pods.logData


