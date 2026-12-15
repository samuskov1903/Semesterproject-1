class Navigation:
    def __init__(self):

        self.første_rute_start = ["right", "straight", "straight",
               "end"]
        self.første_rute_1_frem = ["backward180", "straight", "right",
                      "end"]
        self.første_rute_1_tilbage = ["backward180", "left", "straight",
                             "end"]
        self.første_rute_2_frem = ["backward180", "right", "straight",
                          "straight", "right", "end"]
        self.første_rute_2_tilbage = ["backward180", "left", "straight", 
                            "straight", "left", "end"]
        self.første_rute_3_frem = ["backward180", "right", "straight",
                          "left", "right", "right45", 
                          "right45", "straight", "end"]
        self.første_rute_3_tilbage = ["backward180", "left45",
                              "left45" , "left", "right", 
                              "straight", "left", "end"]
        self.første_rute_4_frem = ["backward180", "straight", "straight",
                          "right", "left", "straight", "end"]
        self.første_rute_4_tilbage = ["backward180", "straight", "right",
                             "left", "straight", "straight", "end"]
        self.første_rute_5_frem = ["backward180", "straight", "straight", 
                          "right", "left", "right",
                          "right", "end"]
        self.første_rute_5_tilbage = ["backward180","left", "left", 
                            "right", "left", "straight",
                            "straight", "end"]
        self.første_rute = [self.første_rute_start, 
                            self.første_rute_1_frem, self.første_rute_1_tilbage,
                            self.første_rute_2_frem, self.første_rute_2_tilbage,
                            self.første_rute_3_frem, self.første_rute_3_tilbage,
                            self.første_rute_4_frem, self.første_rute_4_tilbage,
                            self.første_rute_5_frem, self.første_rute_5_tilbage,]

        
        self.anden_rute_start_fra_start = ["straight", "straight", "left45",
                                            "test", "left45","end"]
        self.anden_rute_start_fra_start = ["backward180", "straight", "straight",
                                           "right", "straight", "left45", "test", 
                                           "left45", "end"]
        
        self.anden_rute_1_frem = ["backward180", "left45", "left45", 
                               "left","end"]
        
        self.anden_rute_1_tilbage = ["backward180", "right", "right45"
                                  "right45", "end"]
        
        self.anden_rute_2_frem = ["backward180", "left45", "left45", 
                               "straight", "right", "end"]
        self.anden_rute_2_fremalt = ["backward180", "left45", "test" ,
                                  "left45", "left","left", "left", 
                                  "end" ]
        
        self.anden_rute_2_tilbage = ["backward180", "left", "straight", 
                                  "right45", "right45", "end"]
        self.anden_rute_2_tilbagealt = ["backward180", "right", "right",
                                     "right", "right45", "test", "right45", 
                                     "end"]
        
        self.anden_rute_3_frem = ["backward180", "right45", "right45",
                               "right", "end"]
        
        self.anden_rute_3_tilbage = ["backward180", "left", "left45", 
                                  "left45", "end"]
        
        self.anden_rute_4_frem = ["backward180", "right45", "right45", 
                               "straight", "straight", "straight", 
                               "end"]
        
        self.anden_rute_4_tilbage = ["backward180", "straight", "straight",
                                  "straight", "left45", "left45",
                                  "end"]
        
        self.anden_rute_5_frem = ["backward180", "right45", "test", 
                               "right45", "right", "left"
                               "right", "end"]
        
        self.anden_rute_5_tilbage = ["backward180", "left", "right",
                                  "left", "left45", "test", 
                                  "left45", "end"]

