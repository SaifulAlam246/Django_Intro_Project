from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

class Task(models.Model):
		# ****New Addded Now****
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed')
    ]
    ##################-Upto Here-###################
    project = models.ForeignKey(
        "Project",
        on_delete=models.CASCADE,
        default=1
    )
    assigned_to = models.ManyToManyField(Employee, related_name='tasks')
    title = models.CharField(max_length=250)
    description = models.TextField()
    due_date = models.DateField()
    
    # ****New Addded Now****
    status = models.CharField(
        max_length=15, choices=STATUS_CHOICES, default="PENDING")
    ##################-Upto Here-###################
    
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # details
		
		# ****New Addded Now****
    def __str__(self):
        return self.title
    ##################-Upto Here-###################
class TaskDetail(models.Model):
    HIGH = 'H'
    MEDIUM = 'M'
    LOW = 'L'
    PRIORITY_OPTIONS = (
        (HIGH, 'High'),
        (MEDIUM, 'Medium'),
        (LOW, 'Low')
    )
    task = models.OneToOneField(
        Task,
        on_delete=models.CASCADE,
        related_name='details',
    )
    # assigned_to = models.CharField(max_length=100)
    priority = models.CharField(
        max_length=1, choices=PRIORITY_OPTIONS, default=LOW)
        
    # ****New Addded Now****
    notes = models.TextField(blank=True, null=True)
		##################-Upto Here-###################
		
		# ****New Addded Now****
    def __str__(self):
        return f"Details form Task {self.task.title}"
    ##################-Upto Here-###################

class Project(models.Model):
    name = models.CharField(max_length=100)
	  
	  # ****New Addded Now****  
    description = models.TextField(blank=True, null=True)
    ##################-Upto Here-###################
    
    start_date = models.DateField()
		
		# ****New Addded Now****
    def __str__(self):
        return self.name
    ##################-Upto Here-###################