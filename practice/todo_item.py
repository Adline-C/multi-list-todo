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
   def add_item(self,item):
      n=TodoItem(item)
      self.items.append(n)
   def count_completed(self):
      count=0
      for i in self.items:
         if i.done==True:
            count+=1
      return count
   def unfinished_items(self):
      unfinished = []
      for i in self.items:
            if i.done == False:
                  unfinished.append(i)
      return unfinished
   def remove_item(self):
      r_item_name=input("Which item do u want to remove? ").strip()
      for i in self.items:
         if i.name.lower() == r_item_name.lower():
            self.items.remove(i)
            print(f"{r_item_name} has been removed from the list.")
      print("Item not found in the list.")
      return
   def progress(self):
      return(f"{self.count_completed()} done out of {len(self.items)} items")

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
s2.add_item("groceries")
s2.add_item("lunch")
for i in s2.items:
   print(i.name)
s2.items[0].toggle()
print(s2.progress())
s2.items[0].toggle()
print(s2.progress())
s2.remove_item()
for i in s2.items:
   print(i.name)
  