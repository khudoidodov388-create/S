from telebot.types import InputMediaPhoto, InputMediaVideo
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse, urlunparse
from instaloader.structures import Post
from instaloader import Instaloader
from bs4 import BeautifulSoup
from telebot import types
import requests
import telebot
import yt_dlp
import html  
import time
import glob
import os
import re



bot = telebot.TeleBot("8337315541:AAGwHuYwMuiMFQhex177OpoY1CIbwzkF_io")

# ------------------------------ commands bot ------------------------------
def bot_commands():
    commands = [
        types.BotCommand(command='/start', description='🚀 Запустить бота'),
        types.BotCommand(command='/help', description='❓ Помощь и команды'),
        types.BotCommand(command='/feedback', description='✉️ Обратная связь'),
        types.BotCommand(command='/about', description='📖 О боте'),
    ]
    bot.set_my_commands(commands)
# --------------------------------------------------------------------------


# ------------------------------ command help ------------------------------
@bot.message_handler(commands=['help'])
def help(message):
    help_text = (
        "❓ <b>Помощь по командам</b>\n\n"
        "🚀 /start — Запустить бота\n"
        "📖 /help — Показать это сообщение\n"
        "✉️ /feedback — Обратная связь\n"
        "ℹ️ /about — Информация о боте\n\n"
        "📌 <b>Поддерживаемые ссылки для загрузки:</b>\n"
        "   • Instagram (кроме сторис) 📷\n"
        "   • TikTok  🎥\n"
        "   • Pinterest 📌\n"
        "   • YouTube ▶️\n\n"
        "❗️ <b>Важно:</b> Ссылки из других источников или Instagram сторис не поддерживаются."
    )
    bot.send_message(message.chat.id, help_text, parse_mode='HTML')
# --------------------------------------------------------------------------


# ------------------------------ command about -----------------------------
@bot.message_handler(commands=['about'])
def about(message):
    about_text = (
        "🤖 <b>О боте ApiAsBot</b>\n\n"
        "Этот бот помогает быстро скачивать и сохранять файлы с популярных платформ:\n"
        "— Instagram (кроме сторис)\n"
        "— TikTok\n"
        "— Pinterest\n"
        "— YouTube\n\n"
        "Просто отправьте ссылку, и бот загрузит её для вас.\n\n"
        "Создатель: @kabir_0067\n"
        "Версия: 1.0\n"
        "Если есть вопросы или предложения, используйте команду /feedback."
    )
    bot.send_message(message.chat.id, about_text, parse_mode='HTML')
# --------------------------------------------------------------------------


# ----------------------------command feedback -----------------------------
def get_feedback(message):
    user = message.from_user
    username = user.username or "Не указан"
    first_name = user.first_name or ""
    last_name = user.last_name or ""

    # ЭКРАНИРУЕМ пользовательский ввод и поля, чтобы не ломать HTML
    safe_username = html.escape(username)
    safe_first = html.escape(first_name)
    safe_last = html.escape(last_name)
    safe_feedback = html.escape(message.text or "")

    formatted_feedback = (
        f"🆕 <b>Новый отзыв</b>\n\n"
        f"👤 Пользователь: @{safe_username}\n"
        f"📝 Имя: {safe_first} {safe_last}\n\n"
        f"💬 Отзыв:\n{safe_feedback}"
    )

    bot.send_message(chat_id=7205513397, text=formatted_feedback, parse_mode='HTML')

@bot.message_handler(commands=['feedback'])
def feedback_handler(message):
    bot.send_message(
        message.chat.id,
        "📝 <b>Пожалуйста, отправьте ваш отзыв или предложение</b>\n\n"
        "Ваше мнение очень важно для нас! Спасибо, что помогаете сделать бота лучше.",
        parse_mode='HTML'
    )
    bot.register_next_step_handler(message, get_feedback)
# --------------------------------------------------------------------------


# -----------------------------command start-- -----------------------------
@bot.message_handler(commands=['start'])
def start(message):
    name = message.from_user.first_name or "друг"
    safe_name = html.escape(name)
    welcome_text = (
        f"👋 Привет, <b>{safe_name}</b>!\n\n"
        "Я — бот <b>SaveAsBot</b>.\n"
        "Помогаю быстро сохранять и скачивать файлы из Instagram, TikTok, Pinterest и YouTube.\n\n"
        "🎉 Добро пожаловать!\n\n"
        "Вы можете отправить мне ссылку из Instagram, Pinterest, TikTok или YouTube, "
        "откуда нужно выгрузить фото, видео и текст — через пару секунд эта фотка или видео будут у вас!\n\n"
        "📌 На данный момент я поддерживаю:\n"
        "• Фото\n"
        "• Видео\n"
        "• Медигруп\n"
        "• Текст\n"
        "• Файл из Instagram, Pinterest, TikTok и YouTube\n\n"
        "Спасибо, что пользуетесь мной! ❤️"
    )
    bot.send_message(message.chat.id, welcome_text, parse_mode='HTML')
# --------------------------------------------------------------------------




# -----------------------------settings installer --------------------------
MAX_FILE_SIZE = 50 * 1024 * 1024 
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'

def within_limit(file_path: str) -> bool:
    return os.path.exists(file_path) and os.path.getsize(file_path) <= MAX_FILE_SIZE

def safe(text: str) -> str:
    return html.escape(str(text))

def requests_get_with_retry(url: str, headers: dict, timeout: int, retries: int = 3) -> requests.Response:
    for attempt in range(retries):
        try:
            response = requests.get(url, headers=headers, timeout=timeout)
            if response.status_code == 200:
                return response
        except requests.RequestException:
            if attempt == retries - 1:
                return None
            time.sleep(2 ** attempt)
    return None

def make_album_media(file_paths: list) -> tuple[list[list[types.InputMedia]], list]:
    media = []
    opened = []
    batch = []
    for path in file_paths:
        ext = path.rsplit('.', 1)[-1].lower()
        with open(path, 'rb') as f:
            content = f.read()
        opened.append(content)
        if ext in ('mp4', 'mov'):
            media.append(types.InputMediaVideo(media=content))
        elif ext in ('jpg', 'jpeg', 'png', 'webp'):
            media.append(types.InputMediaPhoto(media=content))
        if len(media) == 10: 
            batch.append(media)
            media = []
    if media:
        batch.append(media)
    return batch, opened

def close_opened(opened: list):
    pass

def cleanup(file_paths: list):
    for path in file_paths:
        if os.path.exists(path):
            try:
                os.remove(path)
            except OSError:
                pass

def send_description(bot, user_id: int, description: str):
    if description.strip():
        bot.send_message(user_id, f"📝 Описание: {safe(description)}", parse_mode='HTML')


def ig_short_code_from_url(url: str) -> str:
    m = re.search(r'instagram\.com/(?:p|reel|tv)/([^/?#]+)', url)
    return m.group(1) if m else None

def ig_download_with_instaloader(url: str, user_id: int) -> tuple[str, list]:
    sc = ig_short_code_from_url(url)
    if not sc:
        raise Exception("Instagram: ссылка не распознана (нет shortcode).")

    L = Instaloader(
        download_pictures=False,
        download_videos=False,
        compress_json=False,
        download_video_thumbnails=False,
        save_metadata=False,
        post_metadata_txt_pattern=None,
        dirname_pattern=None,
        filename_pattern=None,
        quiet=True,
        max_connection_attempts=2,
        user_agent=UA,
    )

    try:
        post = Post.from_shortcode(L.context, sc)
    except Exception as e:
        raise Exception(f"Не удалось загрузить пост: {str(e)} (возможно, приватный аккаунт)")

    items = []
    if post.typename == "GraphSidecar":
        for n in post.get_sidecar_nodes():
            if getattr(n, "is_video", False):
                items.append(("video", n.video_url))
            else:
                items.append(("image", n.display_url))
    else:
        if post.is_video:
            items.append(("video", post.video_url))
        else:
            items.append(("image", post.url))

    desc = post.caption or ""
    headers = {'User-Agent': UA, 'Referer': 'https://www.instagram.com/'}
    local_paths = []
    for i, (kind, u) in enumerate(items, start=1):
        if not u:
            continue
        ext = ".mp4" if kind == "video" else ".jpg"
        r = requests_get_with_retry(u, headers=headers, timeout=20)
        if not r or r.status_code != 200:
            continue
        ctype = (r.headers.get("Content-Type") or "").lower()
        if kind == "image":
            if "png" in ctype:
                ext = ".png"
            elif "webp" in ctype:
                ext = ".webp"
            else:
                ext = ".jpg"
        path = f'ig_{user_id}_{i}{ext}'
        with open(path, "wb") as f:
            f.write(r.content)
        if within_limit(path):
            local_paths.append(path)
        else:
            os.remove(path)

    return desc, local_paths

def tiktok_extract_photo_images(html_content: str) -> list:
    soup = BeautifulSoup(html_content, 'html.parser')
    images = soup.find_all('img', src=re.compile(r'tiktokcdn\.com'))
    return [img['src'] for img in images]
# --------------------------------------------------------------------------


# -----------------------------settings installer --------------------------
@bot.message_handler(func=lambda sms: True)
def installers(sms):
    user_id = sms.from_user.id
    link = (sms.text or '').strip()

    try:
        if ('instagram.com/p/' in link) or ('instagram.com/reel/' in link) or ('instagram.com/tv/' in link):
            try:
                desc, files = ig_download_with_instaloader(link, user_id)
                if not files:
                    bot.send_message(user_id, "❌ Instagram: медиа не найдено (анонимный доступ ограничен).", parse_mode='HTML')
                    return

                batches, opened = make_album_media(files)
                any_sent = False
                for b in batches:
                    if b:
                        bot.send_media_group(user_id, b, timeout=120)
                        any_sent = True
                close_opened(opened)
                cleanup(files)

                if any_sent:
                    send_description(bot, user_id, desc)
                else:
                    bot.send_message(user_id, "❌ Instagram: файлы слишком большие или неподдерживаемые.", parse_mode='HTML')

            except Exception as e:
                bot.send_message(user_id, f"❌ Instagram: {safe(str(e))}", parse_mode='HTML')

        elif 'tiktok.com' in link or 'vt.tiktok.com' in link:
            parsed = urlparse(link)
            clean = urlunparse((parsed.scheme, parsed.netloc, parsed.path, '', '', ''))
            sent_any = False
            desc_txt = ""

            is_photo_url = '/photo/' in clean
            if not is_photo_url:
                ydl_opts = {
                    'outtmpl': f'tt_{user_id}_%(id)s.%(ext)s',
                    'format': 'bestvideo*+bestaudio/best/best[ext=mp4]',
                    'noplaylist': True,
                    'quiet': True,
                    'http_headers': {'User-Agent': UA, 'Referer': 'https://www.tiktok.com/'},
                }
                try:
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        info = ydl.extract_info(clean, download=True)
                    desc_txt = info.get('title') or info.get('description') or ''
                    files = glob.glob(f'tt_{user_id}_*.*')
                    if files:
                        batches, opened = make_album_media(files)
                        for b in batches:
                            if b:
                                bot.send_media_group(user_id, b, timeout=120)
                                sent_any = True
                        close_opened(opened)
                        if sent_any:
                            send_description(bot, user_id, desc_txt)
                        cleanup(files)
                        return 
                except Exception as ydl_error:
                    bot.send_message(user_id, f"⚠️ yt-dlp failed: {safe(str(ydl_error))}. Trying Playwright for photos...", parse_mode='HTML')
            try:
                from playwright.sync_api import sync_playwright
                with sync_playwright() as p:
                    browser = p.chromium.launch(headless=True)
                    context = browser.new_context(user_agent=UA)
                    if os.path.exists('cookies.txt'):
                        with open('cookies.txt', 'r', encoding='utf-8', errors='ignore') as f:
                            raw = [line.strip().split('\t') for line in f if line.strip() and not line.startswith('#')]
                            cookies = [{'name': c[5], 'value': c[6], 'domain': c[0], 'path': c[2]} for c in raw if len(c) >= 7]
                            context.add_cookies(cookies)
                    page = context.new_page()
                    page.goto(clean, wait_until='networkidle', timeout=60000)  

                    meta_desc = page.query_selector('meta[name="description"]')
                    if meta_desc:
                        desc_txt = meta_desc.get_attribute('content') or desc_txt

                    img_urls = []
                    try:
                        json_script = page.evaluate("""
                            () => {
                                const el = document.querySelector('script[id="__UNIVERSAL_DATA_FOR_REHYDRATION__"]');
                                if (!el) return null;
                                try {
                                    const data = JSON.parse(el.textContent);
                                    const userDetail = data.__DEFAULT_SCOPE__?.['webapp.user-detail'];
                                    if (!userDetail) return [];
                                    // Handle both photo and video posts
                                    const items = userDetail.itemList || userDetail.itemExperiment?.photo_post || {};
                                    return items.images || [];
                                } catch (e) {
                                    return [];
                                }
                            }
                        """)
                        if json_script:
                            img_urls = [img['url'] for img in json_script if img.get('url')]
                    except Exception as eval_error:
                        bot.send_message(user_id, f"⚠️ Failed to parse JSON: {safe(str(eval_error))}", parse_mode='HTML')

                    if not img_urls:
                        images = page.query_selector_all('img[src*="tiktokcdn.com"]')
                        img_urls = [img.get_attribute('src') for img in images if img.get_attribute('src')]

                    browser.close()

                    if img_urls:
                        local_paths = []
                        headers_tt = {'User-Agent': UA, 'Referer': 'https://www.tiktok.com/'}
                        for i, u in enumerate(img_urls[:20]):  
                            r = requests_get_with_retry(u, headers=headers_tt, timeout=20)
                            if not r or r.status_code != 200:
                                continue
                            ctype = r.headers.get('Content-Type', '').lower()
                            ext = '.jpg' if 'jpeg' in ctype else ('.png' if 'png' in ctype else '.webp')
                            path = f'tt_img_{user_id}_{i}{ext}'
                            with open(path, 'wb') as f:
                                f.write(r.content)
                            if within_limit(path):
                                local_paths.append(path)
                            else:
                                os.remove(path)

                        if local_paths:
                            batches, opened = make_album_media(local_paths)
                            for b in batches:
                                if b:
                                    bot.send_media_group(user_id, b, timeout=120)
                                    sent_any = True
                            close_opened(opened)
                            cleanup(local_paths)
                            if sent_any:
                                send_description(bot, user_id, desc_txt)
                        else:
                            bot.send_message(user_id, "❌ TikTok: не удалось отправить изображения (слишком большие или неподдерживаемые).", parse_mode='HTML')
                    else:
                        bot.send_message(user_id, "❌ TikTok: не удалось отправить изображения", parse_mode='HTML')

            except Exception as pw_error:
                bot.send_message(user_id, f"❌ TikTok: не удалось отправить изображения", parse_mode='HTML')
            if not sent_any:
                bot.send_message(user_id, "❌ TikTok: не удалось извлечь медиа (видео/фото). Проверьте ссылку или обновите yt-dlp: yt-dlp -U", parse_mode='HTML')

        elif 'youtube.com' in link or 'youtu.be' in link:
                filename = f'youtube_media_{user_id}.mp4'
                ydl_opts = {
                    'format': 'best[height<=720][ext=mp4]/best[ext=mp4]/best',
                    'outtmpl': filename,
                    'noplaylist': True,
                    'merge_output_format': 'mp4',
                    'postprocessors': [],
                    'quiet': True,
                }
                try:
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        info = ydl.extract_info(link, download=True)
                        description = info.get('description', 'Описание отсутствует')

                    if os.path.exists(filename):
                        if os.path.getsize(filename) > 500 * 1024 * 1024:
                            bot.send_message(user_id, "❌ Файл слишком большой для отправки! (Максимум 500 МБ)", timeout=120)
                            os.remove(filename)
                        else:
                            with open(filename, 'rb') as video:
                                bot.send_video(user_id, video, timeout=120, caption="Спасибо, что пользуетесь @PySaveAsBot!")
                            bot.send_message(user_id, f"📝 Описание: {description}", timeout=120)
                            os.remove(filename)
                    else:
                        bot.send_message(user_id, "❌ Видео не найдено. Проверьте ссылку.", timeout=120)
                except Exception as e:
                    bot.send_message(user_id, f"❌ Ошибка загрузки: {str(e)}", timeout=120)
                    if os.path.exists(filename):
                        os.remove(filename)
        
        elif 'pin.it' in link or 'pinterest.' in link:
            headers = {'User-Agent': UA, 'Referer': 'https://www.pinterest.com/'}

            def pick_best_video_format(info: dict):
                fmts = info.get('formats') or []
                videos = [f for f in fmts if f.get('vcodec') and f['vcodec'] != 'none']
                if not videos:
                    return None
                pref = sorted(
                    videos,
                    key=lambda f: (
                        0 if ('mp4' in (f.get('ext') or '') or 'avc' in (f.get('vcodec') or '')) else 1,
                        -(f.get('width') or 0),
                        -(f.get('tbr') or 0)
                    )
                )
                return pref[0].get('format_id')

            r = requests_get_with_retry(link, headers, timeout=15)
            if not r:
                bot.send_message(user_id, "❌ Не удалось открыть ссылку Pinterest.", parse_mode='HTML')
                return
            final_url = r.url

            out_base = f'pinterest_{user_id}'
            out_tmpl = out_base + '.%(ext)s'
            files = []
            got_any = False

            try:
                probe_opts = {
                    'quiet': True,
                    'http_headers': headers,
                }
                with yt_dlp.YoutubeDL(probe_opts) as ydl:
                    info = ydl.extract_info(final_url, download=False)

                fmt_id = pick_best_video_format(info)

                if fmt_id:
                    dl_opts = {
                        'outtmpl': out_tmpl,
                        'format': fmt_id,          
                        'noplaylist': True,
                        'quiet': True,
                        'http_headers': headers,
                        'postprocessors': [
                            {'key': 'FFmpegVideoRemuxer', 'preferedformat': 'mp4'},
                            {'key': 'FFmpegVideoConvertor', 'preferedformat': 'mp4'},
                        ],
                        'prefer_ffmpeg': True,
                        'ffmpeg_location': None, 
                    }
                    with yt_dlp.YoutubeDL(dl_opts) as ydl:
                        info2 = ydl.extract_info(final_url, download=True)

                    cand = []
                    if info2.get('requested_downloads'):
                        for d in info2['requested_downloads']:
                            fp = d.get('filepath')
                            if fp and os.path.exists(fp):
                                cand.append(fp)
                    if not cand:
                        cand = glob.glob(out_base + '.*')

                    for fp in cand:
                        if not within_limit(fp):
                            bot.send_message(user_id, "❌ Файл слишком большой для отправки!", parse_mode='HTML')
                            os.remove(fp)
                            continue
                        ext = fp.rsplit('.', 1)[-1].lower()
                        if ext in ('mp4', 'mov', 'm4v'):
                            with open(fp, 'rb') as v:
                                bot.send_video(user_id, v, caption="Спасибо, что пользуетесь @PySaveAsBot!", timeout=120)
                            got_any = True
                        elif ext in ('jpg', 'jpeg', 'png', 'webp'):
                            with open(fp, 'rb') as p:
                                bot.send_photo(user_id, p, caption="Спасибо, что пользуетесь @PySaveAsBot!", timeout=120)
                            got_any = True
                        os.remove(fp)

            except Exception:
                pass
            
            if not got_any:
                m = re.search(r'(https?://i\.pinimg\.com/[^"\']+)', r.text)
                if m:
                    img_url = m.group(1).replace('/236x/', '/originals/')
                    ir = requests_get_with_retry(img_url, headers, timeout=15)
                    if ir and ir.status_code == 200:
                        img_path = out_base + '.jpg'
                        with open(img_path, 'wb') as f:
                            f.write(ir.content)
                        if within_limit(img_path):
                            with open(img_path, 'rb') as p:
                                bot.send_photo(user_id, p, caption="Спасибо, что пользуетесь @PySaveAsBot!", timeout=120)
                            got_any = True
                        os.remove(img_path)

            if not got_any:
                bot.send_message(user_id, "❌ У этого пина нет доступного видео. Картинку тоже не удалось достать.", parse_mode='HTML')

        else:
            bot.send_message(
                user_id,
                "❌ Неподдерживаемая ссылка.\nПоддержка: Instagram (reels/пост), TikTok (видео), Pinterest (видео/картинка).",
                parse_mode='HTML'
            )
    except Exception as e:
        bot.send_message(user_id, f"❌ Непредвиденная ошибка: {safe(str(e))}", parse_mode='HTML')
# --------------------------------------------------------------------------



bot_commands()
bot.polling(none_stop=True)