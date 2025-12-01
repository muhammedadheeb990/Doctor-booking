from django import forms


from.models import Booking, ContactUs

class DateInput(forms.DateInput):
    input_type = 'date'

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'
        
        widgets = {
            'booking_date' : DateInput(),
        }
        
        labels = {
            'p_name' : "Patient Name: ",
            'p_phone' : "Patient Phone: ",
            'p_email' : "Patient Email: ",
            'doc_name' : "Doctor Name: ",
            "booking_date" : "Booking Date"
        }
        
        

class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields = ['name', 'email', 'message']