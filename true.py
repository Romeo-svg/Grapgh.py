age=25
status={
    (age <18): "Too young",
    (age==18):"Still too young",
    (18 < age < 20):"Old enough",
    (20 <= age < 40): "Perfect",
    (age >= 40): "Welcome",
}[True]
print(status)