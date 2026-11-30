#Infix to Postfix Conversion and Postfix Evaluation using Stack
import re
def precedence(op):
 if op == '+' or op == '-':
 return 1
 if op == '*' or op == '/':
 return 2
 if op == '^':
 return 3
 return 0
def infix_to_postfix(expression):
 stack = []
 postfix = []
 tokens = re.findall(r'\d+|[()+\-*/^]', expression)
 for ch in tokens:
 if ch.isdigit():
 postfix.append(ch)
 elif ch == '(':
 stack.append(ch)
 elif ch == ')':
 while stack and stack[-1] != '(':
 postfix.append(stack.pop())
 if stack:
 stack.pop()
 else:
 while (stack and stack[-1] != '(' and
 (precedence(stack[-1]) > precedence(ch) or
(precedence(stack[-1]) == precedence(ch)
 and ch != '^'))):
 postfix.append(stack.pop())
 stack.append(ch)
 while stack:
 postfix.append(stack.pop())
 return postfix
def evaluate(postfix):
 stack = []
 for ch in postfix:
 if ch.isdigit():
 stack.append(int(ch))
 else:
 b = stack.pop()
 a = stack.pop()
 if ch == '+':
 stack.append(a + b)
 elif ch == '-':
 stack.append(a - b)
 elif ch == '*':
 stack.append(a * b)
 elif ch == '/':
 stack.append(a / b)
 elif ch == '^':
 stack.append(a ** b)
 return stack.pop()
expression = input("Enter infix expression: ")
postfix = infix_to_postfix(expression)
print("Postfix Expression:", " ".join(postfix))
print("Evaluation:", evaluate(postfix))
