class Navigation:
    def __init__(self):

        self.første_rute_start = ["straight","right", "straight", "straight",
               "endon"]
        self.første_rute_1_frem = ["backward180", "straight", "right",
                      "endoff"]
        self.første_rute_1_tilbage = ["backward180", "left", "straight",
                             "endon"]
        self.første_rute_2_frem = ["backward180", "right", "straight",
                          "straight", "right", "endoff"]
        self.første_rute_2_tilbage = ["backward180", "left", "straight", 
                            "straight", "left", "endon"]
        self.første_rute_3_frem = ["backward180", "right", "straight",
                          "left", "right", "right70", 
                          "right70", "straight", "endoff"]
        self.første_rute_3_tilbage = ["backward180", "left70",
                              "left70" , "left", "right", 
                              "straight", "left", "endon"]
        self.første_rute_4_frem = ["backward180", "straight", "straight",
                          "right", "left", "straight", "endoff"]
        self.første_rute_4_tilbage = ["backward180", "straight", "right",
                             "left", "straight", "straight", "endon"]
        self.første_rute_5_frem = ["backward180", "straight", "straight", 
                          "right", "left", "right",
                          "right", "endoff"]
        self.første_rute_5_tilbage = ["backward180","left", "left", 
                            "right", "left", "straight",
                            "straight", "endon"]
        self.første_rute = [self.første_rute_start, 
                            self.første_rute_1_frem, self.første_rute_1_tilbage,
                            self.første_rute_2_frem, self.første_rute_2_tilbage,
                            self.første_rute_3_frem, self.første_rute_3_tilbage,
                            self.første_rute_4_frem, self.første_rute_4_tilbage,
                            self.første_rute_5_frem]


        self.første_rute_backup_1 = [self.første_rute_start, 
                                    self.første_rute_2_frem, self.første_rute_2_tilbage,
                                    self.første_rute_3_frem, self.første_rute_3_tilbage,
                                    self.første_rute_4_frem, self.første_rute_4_tilbage,
                                    self.første_rute_5_frem ] 
        
        self.første_rute_backup_2 = [self.første_rute_start, 
                                    self.første_rute_3_frem, self.første_rute_3_tilbage,
                                    self.første_rute_4_frem, self.første_rute_4_tilbage,
                                    self.første_rute_5_frem ] 

        self.første_rute_backup_3 = [self.første_rute_start, 
                                    self.første_rute_4_frem, self.første_rute_4_tilbage,
                                    self.første_rute_5_frem]
        self.første_rute_backup_4 = [self.første_rute_start, 
                                    self.første_rute_5_frem] 

        
        self.anden_rute_start_fra_start = ["straight", "straight", "straight", "straight","left70",
                                            "passleft", "left70","endon"]
        self.anden_rute_start_fra_p1 = ["backward180", "straight", "straight",
                                           "right", "straight", "left70", "test", 
                                           "left70", "endon"]
        self.anden_rute_start_fra_5 = ["backward180", "right", "right45", "left70", "left70", "endon"]
        
        self.anden_rute_1_frem = ["backward180", "left70", "left", 
                               "left70","endoff"]
        
        self.anden_rute_1_tilbage = ["backward180", "right70", "right" ,
                                  "right70", "endon"]
        
        self.anden_rute_2_frem = ["backward180", "left70", "left", 
                               "right", "right", "endoff"]
        self.anden_rute_2_fremalt = ["backward180", "left70", "test" ,
                                  "left70", "left","left", "left", 
                                  "endoff" ]
        
        self.anden_rute_2_tilbage = ["backward180", "left", "left70", 
                                  "right70", "right70", "endon"]
        self.anden_rute_2_tilbagealt = ["backward180", "right", "right",
                                     "right", "right70", "passright", "right70", 
                                     "endon"]
        
        self.anden_rute_3_frem = ["backward180", "right70", "right70",
                               "right70", "endoff"]
        
        self.anden_rute_3_tilbage = ["backward180", "left70", "left70", 
                                  "left70", "endon"]
        
        self.anden_rute_4_frem = ["backward180", "right70", "right70", 
                               "left45", "straight", "straight", 
                               "endoff"]
        
        self.anden_rute_4_tilbage = ["backward180", "straight", "straight",
                                  "right45", "left70", "left70",
                                  "endon"]
        
        self.anden_rute_5_frem = ["backward180", "right70", "passright", 
                               "right70", "left", "right",
                               "left", "endoff"]
        
        self.anden_rute_5_tilbage = ["backward180", "right", "left",
                                  "right", "left70", "passleft", 
                                  "left70", "endon"]
        self.anden_rute = [self.anden_rute_start_fra_5,
                           self.anden_rute_1_frem, self.anden_rute_1_tilbage,
                           self.anden_rute_2_frem, self.anden_rute_2_tilbage,
                           self.anden_rute_3_frem, self.anden_rute_3_tilbage,
                           self.anden_rute_4_frem, self.anden_rute_4_tilbage,
                           self.anden_rute_5_frem]
        self.anden_rute_backup_start = [self.anden_rute_start_fra_start,
                           self.anden_rute_1_frem, self.anden_rute_1_tilbage,
                           self.anden_rute_2_frem, self.anden_rute_2_tilbage,
                           self.anden_rute_3_frem, self.anden_rute_3_tilbage,
                           self.anden_rute_4_frem, self.anden_rute_4_tilbage,
                           self.anden_rute_5_frem]
        
        self.anden_rute_backup_1 = [self.anden_rute_start_fra_start,
                           self.anden_rute_2_frem, self.anden_rute_2_tilbage,
                           self.anden_rute_3_frem, self.anden_rute_3_tilbage,
                           self.anden_rute_4_frem, self.anden_rute_4_tilbage,
                           self.anden_rute_5_frem]
        
        self.anden_rute_backup_2 = [self.anden_rute_start_fra_start,
                           self.anden_rute_3_frem, self.anden_rute_3_tilbage,
                           self.anden_rute_4_frem, self.anden_rute_4_tilbage,
                           self.anden_rute_5_frem]

        self.anden_rute_backup_3 = [ self.anden_rute_start_fra_start,
                           self.anden_rute_4_frem, self.anden_rute_4_tilbage,
                           self.anden_rute_5_frem]
        
        self.anden_rute_backup_4 = [ self.anden_rute_start_fra_start,
                           self.anden_rute_5_frem]
        
        
        
        self.final_rute = [self.første_rute, self.anden_rute]

        self.final_rute_backup_1 = [self.første_rute_backup_1, self.anden_rute]
        self.final_rute_backup_2 = [self.første_rute_backup_2, self.anden_rute]
        self.anden_rute_backup_3 = [self.første_rute_backup_3, self.anden_rute]
        self.anden_rute_backup_4 = [self.første_rute_backup_4, self.anden_rute]
        self.anden_rute_backup_5 = [self.anden_rute_start_fra_start]
        self.anden_rute_backup_6 = [self.anden_rute_backup_1]
        self.anden_rute_backup_7 = [self.anden_rute_backup_2]
        self.anden_rute_backup_8 = [self.anden_rute_backup_3]
        self.anden_rute_backup_9 = [self.anden_rute_backup_4]
        

