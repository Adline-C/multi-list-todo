class TodoItem:
    def __init__(self,name):
       self.name = name.strip()
       self.done = False
       if name == "" or name.strip() == "" or len(name) > 200:
          raise ValueError("Please enter a valid task name. Task name shouldn't exceed 200 characters.")
    def toggle(self):
       if self.done == True:
          self.done = False
       else:
          self.done = True
class TodoList:
   def __init__(self,title):
      self.items = []
      self.title=title
   def add_item(self,name):
      item=TodoItem(name)
      self.items.append(item)
try:
   s1=TodoItem("           ")
   print(s1.name)
   print(s1.done)
   s1.toggle()
   print(s1.done)
   s1.toggle()
   print(s1.done)
except ValueError as e:
   print("Error:",e)
s2=TodoList("Buy Milk")
s2.add_item("milk")
for i in s2.items:
   print(i.name)