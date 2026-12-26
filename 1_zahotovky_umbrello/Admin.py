from Person import *
from Booking import *
from MenuItem import *

class Admin(Person):

  """
   Адміністратор, який розглядає бронювання і веде меню


  :version:
  :author:
  """

  """ ATTRIBUTES

  login  (private)

  passwordHash  (private)

  """

  def signIn(self, password: str):
    """
     

    @param string password : 
    @return bool :
    @author
    """
    pass

  def reviewBooking(self, booking: Booking):
    """
     

    @param Booking booking : 
    @return  :
    @author
    """
    pass

  def updateMenu(self, item: MenuItem):
    """
     

    @param MenuItem item : 
    @return  :
    @author
    """
    pass



