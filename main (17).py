st=[]
temp=head
while temp!=None:
    st.append(temp.val)
    temp=temp.next
temp=head
while temp!=None:
    temp.val=st.pop()
    temp=temp.next
    temp=head
    prev=None
while temp!=None:
    front=temp.next
    temp.next=prev
    prev=temp
    temp=front
return prev

 

 