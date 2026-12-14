class Navigation:
    def __init__(self):

        self.rutestart = ["right", "straight", "straight",
               "end"]
        self.rute1frem = ["backward180", "straight", "right",
                      "end"]
        self.rute1tilbage = ["backward180", "left", "straight",
                             "end"]
        self.rute2frem = ["backward180", "right", "straight",
                          "straight", "right", "end"]
        self.rute2tilbage = ["backward180", "left", "straight", 
                            "straight", "left", "end"]
        self.rute3frem = ["backward180", "right", "straight",
                          "left", "right", "right45", 
                          "right45", "straight", "end"]
        self.rute3tilbage = ["backward180", "left45",
                             "left", "right", "straight",
                              "left", "end"]
        self.rute4frem = ["backward180", "straight", "straight",
                          "right", "left", "straight", "end"]
        self.rute4tilbage = ["backward180", "straight", "right",
                             "left", "straight", "straight", "end"]
        self.rute5frem = ["backward180", "straight", "straight", 
                          "right", "left", "right",
                          "right", "end"]
        self.rute5tilbage = ["backward180","left", "left", 
                            "right", "left", "straight",
                            "straight", "end"]

        
        self.andenrutestart = []
        
        self.andenrute1frem = ["backward180", "left45", "left45", 
                               "left","end"]
        
        self.andenrute1tilbage = ["backward180", "right", "right45"
                                  "right45", "end"]
        
        self.andenrute2frem = ["backward180", "left45", "left45", 
                               "straight", "right", "end"]
        self.andenrute2fremalt = ["backward180", "left45", "test" ,
                                  "left45", "left","left", "left", 
                                  "end" ]
        
        self.andenrute2tilbage = ["backward180", "left", "straight", 
                                  "right45", "right45", "end"]
        self.andenrute2tilbagealt = ["backward180", "right", "right",
                                     "right", "right45", "test", "right45", 
                                     "end"]
        
        self.andenrute3frem = ["backward180", "right45", "right45",
                               "right", "end"]
        
        self.andenrute3tilbage = ["backward180", "left", "left45", 
                                  "left45", "end"]
        
        self.andenrute4frem = ["backward180", "right45", "right45", 
                               "straight", "straight", "straight", 
                               "end"]
        
        self.andenrute4tilbage = ["backward180", "straight", "straight",
                                  "straight", "left45", "left45",
                                  "end"]
        
        self.andenrute5frem = ["backward180", "right45", "test", 
                               "right45", "right", "left"
                               "right", "end"]
        
        self.andenrute5tilbage = ["backward180", "left", "right",
                                  "left", "left45", "test", 
                                  "left45", "end"]

