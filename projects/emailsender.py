import smtplib

to = input("Enter the email of recipent:\n")

content = input("Enter the content for mail:\n")

def sendmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com',587)
    #ehlo make communication between smtp server and gmail
    server.ehlo()
    server.starttls() #start the session
    server.login('senderemail@gmail.com','1234')
    server.sendmail('sendermail@gmail.com', to, content)
    server.close()
    
sendmail(to, content)