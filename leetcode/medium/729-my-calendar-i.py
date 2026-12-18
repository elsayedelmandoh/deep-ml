"""729. My Calendar I
LeetCode - Medium

Implement a calendar that accepts an event only when it does not overlap an
already booked one, where two events overlap when they share any time.

Approach: keep the accepted intervals in a list. A new interval is rejected when
it overlaps any stored one, which is the case when it starts before that interval
ends and ends after it starts; otherwise it is appended.
"""

class MyCalendar(object):

    def __init__(self):
        self.booking = []
        

    def book(self, start, end):
        for x , y in self.booking:
            if x < end and start< y:
                return False
        self.booking.append((start,end))
        return True
        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(start,end)