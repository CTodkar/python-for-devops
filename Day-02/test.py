String1 = "arn:aws:ec2:us-east-1:123456789012:instance/i-0abcd1234efgh5678"

String2 = (String1.split("/")[1])

print(String2.upper())