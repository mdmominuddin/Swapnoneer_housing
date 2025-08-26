from django.db import models
from django.contrib.auth.models import AbstractUser

#for authentications

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('manager', 'Manager'),
        ('viewer', 'Viewer'),
    ]

    role = models.CharField(max_length=100, choices=ROLE_CHOICES)

# members

from django.db import models

class Members(models.Model):
    """
    Represents a member of the housing society.

    This model stores key information about each member, including their name,
    the number of shares they own, an optional photo, and their home district.
    """
    
    # Stores the full name of the member. CharField is suitable for short strings.
    member_name = models.CharField(
        max_length=100, 
        verbose_name="Member's Name",
        help_text="Full name of the society member."
    )
    
    # Stores the number of shares the member owns. 
    # PositiveIntegerField is used to ensure the value is not negative.
    share_own = models.PositiveIntegerField(
        default=1,
        verbose_name="Shares Owned",
        help_text="Number of shares owned by the member."
    )
    
    # Stores the member's photo. ImageField handles image uploads.
    # We set null=True and blank=True to make the photo optional.
    member_photo = models.ImageField(
        upload_to='members_photos/', 
        null=True, 
        blank=True,
        verbose_name="Member's Photo",
        help_text="Photo of the society member."
    )
    
    # Stores the member's home district. CharField is used for the string value.
    home_district = models.CharField(
        max_length=50,
        verbose_name="Home District",
        help_text="The home district of the member."
    )

    class Meta:
        # A human-readable name for the model in the Django admin interface.
        verbose_name = "Society Member"
        verbose_name_plural = "Society Members"
        # Adds default ordering by member name for better display.
        ordering = ['member_name']

    def __str__(self):
        """
        Returns a string representation of the model instance.
        This is what shows up in the Django admin and is useful for debugging.
        """
        return f"{self.member_name} - {self.share_own} shares"



class ExpenseHead(models.Model):
    expense_head_name = models.CharField(max_length=100)

    def __str__(self):
        return self.expense_head_namehead_name


class ContributionPlan(models.Model):
    date_of_decision = models.DateField(editable=True)
    contribution_rate = models.DecimalField()
    def __str__(self):
        return f"{self.date_of_decision} - {self.contribution_rate}"

class FundDeposition(models.Model):
    """
    Represents a record of a fund deposition made by a society member.

    This model links a deposit to a specific member and records the date
    and amount of the transaction.
    """
    
    # The date the fund was deposited.
    deposit_date = models.DateField(
        verbose_name="Date of Deposit",
        help_text="The date the funds were deposited."
    )
    
    # Establishes a Many-to-One relationship with the Members model.
    # on_delete=models.CASCADE means that if a Member is deleted, all their
    # associated fund depositions will also be deleted to maintain data integrity.
    deposit_by = models.ForeignKey(
        Members, 
        on_delete=models.CASCADE,
        verbose_name="Deposited By",
        help_text="The member who made this deposit."
    )
    
    # Stores the deposit amount. DecimalField is used for financial data
    # to avoid floating-point errors. max_digits and decimal_places are required.
    deposit_amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name="Deposit Amount",
        help_text="The amount of funds deposited."
    )

    class Meta:
        # A human-readable name for the model in the Django admin interface.
        verbose_name = "Fund Deposition"
        verbose_name_plural = "Fund Depositions"
        # Orders the depositions by date in descending order by default.
        ordering = ['-deposit_date']

    def __str__(self):
        """
        Returns a string representation of the model instance.
        This provides a clear summary in the Django admin.
        """
        # We use f-string formatting to create a readable representation.
        # The deposit_by field will automatically display the string from the
        # __str__ method of the linked Members model.
        return f"Deposit of {self.deposit_amount} on {self.deposit_date} by {self.deposit_by}"



class ExpenseDetials(models.Model):
    expense_date = models.DateField(auto_now_add=True)
    expense_head = models.ForeignKey(ExpenseHead, on_delete=models.CASCADE, related_name='expenses')
    expense_description = models.CharField(max_length=200)
    expense_amount = models.DecimalField()
    expense_vouche = models.UploadField(null = True)
    is_audited = models.BooleanField()

    def __str__(self):
        return f"{self.expense_date} - {self.expense_head} - {self.expense_amount}"
