import flet as ft
from database import create_tables
def main(page: ft.Page):
    create_tables()
    # تنظیمات اصلی صفحه
    page.title = "مدیریت سالن زیبایی"
    page.bgcolor = "#F5F1EA"
    page.padding = 20
    page.rtl = True
    page.window.width = 1200
    page.window.height = 800
    # ساخت کارت های آماری
    def make_card(title, value, description):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        title,
                        size=15,
                        color="#887B6B"
                    ),
                    ft.Text(
                        value,
                        size=25,
                        weight=ft.FontWeight.BOLD,
                        color="#66594F"
                    ),
                    ft.Text(
                        description,
                        size=12,
                        color="#A89C90"
                    )
                ],
                spacing=10
            ),
            bgcolor="#FFFFFF",
            padding=20,
            border_radius=18,
            expand=True
        )
    # اطلاعات آماری سالن
    cards = ft.Row(
        controls=[
            make_card("کل مشتریان", "۱۲۵", "مشتریان ثبت شده"),
            make_card("نوبت های امروز", "۸", "نوبت فعال"),
            make_card("درآمد امروز", "۲,۵۰۰,۰۰۰", "تومان"),
            make_card("نوبت های آینده", "۱۸", "رزروهای ثبت شده")
        ],
        spacing=12
    )
    # عنوان داشبورد
    header = ft.Column(
        controls=[
            ft.Text(
                "داشبورد مدیریت سالن زیبایی",
                size=28,
                weight=ft.FontWeight.BOLD,
                color="#66594F"
            ),
            ft.Text(
                "به پنل مدیریت سالن خوش آمدید 🌸",
                size=16,
                color="#887B6B"
            )
        ],
        spacing=10
    )
    #تصویر نمونه طراحی ناخن
    nail_image= ft.Container(
        content=ft.Image(
            src="../assets/images/nail.jfif",
            width=420,
            height=300,
            fit= ft.BoxFit.CONTAIN
        ),
    )
    #گالری نمونه کارهای ناخن
    gallery = ft.Row(
        controls=[ft.Image(
            src="../assets/images/nail2.webp",
            width=180,
            height=160,
            fit=ft.BoxFit.COVER
        ),
        ft.Image(
            src="../assets/images/nail4.jpg",
            width=180,
            height=160,
            fit=ft.BoxFit.COVER
        ),
        ft.Image(    
             src="../assets/images/nail5..jfif",
             width=180,
             height=160,
             fit=ft.BoxFit.COVER
),
    ],
         spacing=15,
         scroll=ft.ScrollMode.AUTO,
)
    # بخش نوبت های پیش رو
    appointments = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "نوبت های پیش رو",
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color="#66594F"
                ),
                ft.Text(
                    "هنوز نوبتی ثبت نشده است.",
                    size=15,
                    color="#887B6B"
                )
            ],
            spacing=15
        ),
        bgcolor="#FFFFFF",
        padding=25,
        border_radius=18
    )
    # محتوای اصلی داشبورد
    dashboard_content = ft.Column(
            controls=[
            header,
            cards,
            ft.Text("گالری نمونه کارهای ما",
                size=21,
                weight=ft.FontWeight.BOLD,
                color="#66594F"
        ),
             gallery,
             appointments
    ],
    spacing=20,
    expand=True,
    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    scroll=ft.ScrollMode.AUTO
)
    # تغییر صفحات با کلیک
    def change_page(page_name):
        dashboard_content.controls.clear()
        if page_name == "داشبورد":
            dashboard_content.controls.extend([
                header,
                cards,
                appointments
            ])
        else:
            dashboard_content.controls.append(
                ft.Text(
                    page_name,
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color="#66594F"
                )
            )
            dashboard_content.controls.append(
                ft.Text(
                    "این بخش به زودی تکمیل می شود.",
                    size=16,
                    color="#887B6B"
                )
            )
        page.update()
    # منوی کناری
    sidebar = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "سالن زیبایی",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF"
                ),
                ft.Divider(color="#D9D3CA"),
                ft.TextButton(
                    "🏠 داشبورد",
                    on_click=lambda e: change_page("داشبورد")
                ),
                ft.TextButton(
                    "👩 مشتریان",
                    on_click=lambda e: change_page("مدیریت مشتریان")
                ),
                ft.TextButton(
                    "📅 مدیریت نوبت ها",
                    on_click=lambda e: change_page("مدیریت نوبت ها")
                ),
                ft.TextButton(
                    "💅 خدمات سالن",
                    on_click=lambda e: change_page("خدمات سالن")
                ),
                ft.TextButton(
                    "💰 امور مالی",
                    on_click=lambda e: change_page("امور مالی")
                ),
                ft.TextButton(
                    "⚙️ تنظیمات",
                    on_click=lambda e: change_page("تنظیمات")
                )
            ],
            spacing=20
        ),
        bgcolor="#A89C90",
        padding=20,
        width=230,
        border_radius=20
    )
    page.add(
        ft.Row(
            controls=[
                sidebar,
                dashboard_content
            ],
            spacing=20,
            expand=True
        )
    )
ft.run(main)
