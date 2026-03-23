

        if ((self.hinder_mid and self.hinder_RIGHT_CURR and self.hinder_LEFT_CURR)): #blindgyde            
            
            self.set_speed_linear(0.0, True)
            self.set_angular_speed(turn_speed, True)
            self.blindgyde = True

        elif not self.hinder_RIGHT_CURR and self.right_last:
            print("FUNDET HUL")
            self.set_angular_speed(-turn_speed, True)
            self.set_speed_linear(0.0, True)
            self.hinder_RIGHT_CURR = True # repeat?


        elif self.hinder_mid:
            self.set_speed_linear(0.0, True)
            self.set_angular_speed(turn_speed, True)

        elif self.hinder_right:
            print("RIGHT")
            self.set_speed_linear(0.0, True)
            self.set_angular_speed(turn_speed, True)

        elif self.hinder_left:
            print("LEFT")
            self.set_speed_linear(0.0, True)
            self.set_angular_speed(-turn_speed, True)
        

        # elif not self.hinder_RIGHT_CURR and not self.hinder_mid:
        #     self.set_angular_speed(-turn_speed, True)
        #     self.set_speed_linear(0.0, True)

        # elif not self.hinder_mid and not self.hinder_left and not self.hinder_right:
        #     self.set_speed_linear(-lin_speed, True)
        #     self.set_angular_speed(0.0, True)
        
        # elif not self.hinder_RIGHT_CURR and self.right_last and not self.hinder_right:
        #     print("FUNDET HUL")
        #     self.set_angular_speed(-turn_speed*2, True)
        #     self.set_speed_linear(0.0, True)
        #     self.hinder_RIGHT_CURR = True # repeat?

        # elif self.hinder_mid:
        #     print("VÆG FORAN")
        #     self.set_angular_speed(-turn_speed, True)
        #     self.set_speed_linear(0.0, True)
        

        elif math.isnan(dist_front):
            self.set_speed_linear(lin_speed, True)
            self.set_angular_speed(0.0, True)

        else:
            self.set_speed_linear(-lin_speed, True)
            self.set_angular_speed(0.0, True)





"""
if self.empty:
            self.set_speed_linear(lin_speed)
            self.set_angular_speed(0.0)
    
        elif self.front < 0.2 :
            if abs(self.length//2 - self.nearest_left_index) < abs(self.length//2 - self.nearest_right_index):
                # turn right
                print("mid_right", self.nearest_left_index, self.nearest_right_index)
                self.set_speed_linear(0.0)
                self.set_angular_speed(angular_speed)
            else:
                # turn left
                print("mid_left", self.nearest_left_index, self.nearest_right_index)
                self.set_speed_linear(0.0)
                self.set_angular_speed(-angular_speed)

        else:
            print("free")

            self.set_speed_linear(-lin_speed)
            self.set_angular_speed(0.0)

"""