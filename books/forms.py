from django import forms
from .models import User, Order, AfterSale

# 用户注册表单
class RegisterForm(forms.ModelForm):
    repwd = forms.CharField(widget=forms.PasswordInput, label="确认密码")
    class Meta:
        model = User
        fields = ["username", "password", "phone"]
        widgets = {
            "password": forms.PasswordInput()
        }

    def clean(self):
        data = self.cleaned_data
        if data.get("password") != data.get("repwd"):
            raise forms.ValidationError("两次输入的密码不一致！")
        return data

# 用户登录表单
class LoginForm(forms.Form):
    username = forms.CharField(label="用户名")
    password = forms.CharField(widget=forms.PasswordInput, label="密码")

# 订单结算表单
class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["address", "phone"]

# 售后申请表单
class AfterSaleForm(forms.ModelForm):
    class Meta:
        model = AfterSale
        fields = ["sale_type", "content"]