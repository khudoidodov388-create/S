from telebot.types import InputMediaPhoto, InputMediaVideo
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse, urlunparse
from bs4 import BeautifulSoup
from telebot import types
from PIL import Image  
import requests
import telebot
import yt_dlp
import html  
import time
import glob
import json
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
        "🤖 <b>О боте SaveAsBot</b>\n\n"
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




# ----------------------------------------FULL ERROR FIX CODE ----------------------------------------
MAX_FILE_SIZE = 80 * 1024 * 1024 
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'

def safe(s: str) -> str:
    return html.escape(s or "")

def within_limit(path: str) -> bool:
    return os.path.exists(path) and os.path.getsize(path) <= MAX_FILE_SIZE

def cleanup(paths):
    if isinstance(paths, (list, tuple, set)):
        for p in paths:
            try:
                if p and os.path.exists(p): os.remove(p)
            except: pass
    else:
        p = paths
        try:
            if p and os.path.exists(p): os.remove(p)
        except: pass

def collect_downloaded(info, fallback_glob=None):
    files = []
    if isinstance(info, dict):
        for d in (info.get('requested_downloads') or []):
            fp = d.get('filepath')
            if fp and os.path.exists(fp): files.append(fp)
        for e in (info.get('entries') or []):
            for d in (e.get('requested_downloads') or []):
                fp = d.get('filepath')
                if fp and os.path.exists(fp): files.append(fp)
    if not files and fallback_glob:
        files = glob.glob(fallback_glob)
    seen, out = set(), []
    for f in files:
        if f not in seen:
            out.append(f); seen.add(f)
    return out

def webp_to_jpg(path: str) -> str:
    if not path.lower().endswith('.webp'):
        return path
    out = path.rsplit('.', 1)[0] + '.jpg'
    try:
        with Image.open(path) as im:
            im.convert('RGB').save(out, 'JPEG', quality=95)
        os.remove(path)
        return out
    except Exception:
        return path

def make_album_media(file_paths):
    media = []
    opened = []
    for fp in file_paths:
        if not within_limit(fp): 
            continue
        ext = fp.rsplit('.', 1)[-1].lower()
        if ext in ('jpg', 'jpeg', 'png', 'webp'):
            fp2 = webp_to_jpg(fp)
            f = open(fp2, 'rb'); opened.append(f)
            media.append(InputMediaPhoto(f))
        elif ext in ('mp4', 'mov', 'm4v'):
            f = open(fp, 'rb'); opened.append(f)
            media.append(InputMediaVideo(f))
    batches = [media[i:i+10] for i in range(0, len(media), 10)]
    return batches, opened

def close_opened(files):
    for f in files:
        try: f.close()
        except: pass

def send_description(bot, chat_id, text: str):
    if text:
        bot.send_message(chat_id, f"📝 <b>Описание:</b>\n{safe(text)}", parse_mode='HTML')

def requests_get_with_retry(url, headers=None, timeout=15, retries=3, backoff=1):
    headers = headers or {}
    for i in range(retries):
        try:
            r = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if i == retries - 1: return None
            time.sleep(backoff*(2**i))

def tiktok_extract_photo_images(page_html: str):
    m = re.search(r'<script id="SIGI_STATE"[^>]*>(.*?)</script>', page_html, flags=re.S)
    if not m:
        return []
    raw = m.group(1)
    try:
        data = json.loads(raw)
    except Exception:
        text = (raw.replace('&quot;', '"')
                    .replace('&amp;', '&')
                    .replace('&lt;', '<')
                    .replace('&gt;', '>')
                    .replace('&#x3D;', '='))
        try:
            data = json.loads(text)
        except Exception:
            return []

    images = []
    item_module = data.get('ItemModule') or {}
    for _, item in item_module.items():
        for img in (item.get('imagePost', {}).get('images') or []):
            urls = img.get('imageURL', {}).get('urlList') or []
            for u in urls:
                if u and 'tiktokcdn' in u:
                    images.append(u)
    seen, out = set(), []
    for u in images:
        if u not in seen:
            out.append(u); seen.add(u)
    return out

def ig_clean_url(url: str) -> str:
    p = urlparse(url)
    path = p.path if p.path.endswith('/') else (p.path + '/')
    return urlunparse((p.scheme or 'https', p.netloc or 'www.instagram.com', path, '', '', ''))

def build_ig_ydl_opts(outtmpl: str) -> dict:
    headers = {'User-Agent': UA, 'Referer': 'https://www.instagram.com/'}
    base = {
        'outtmpl': outtmpl,
        'noplaylist': True,
        'quiet': True,
        'http_headers': headers,
        'extract_flat': False,
        'force_generic_extractor': False,
    }
    if os.path.exists('cookies.txt'):
        base['cookiefile'] = 'cookies.txt'
    else:
        base['cookiesfrombrowser'] = ('chrome', True, None, None)
    return base

def ig_login_probe(url: str, opts: dict) -> tuple[bool, str]:
    try:
        probe = dict(opts)
        probe.pop('outtmpl', None)
        with yt_dlp.YoutubeDL(probe) as ydl:
            info = ydl.extract_info(url, download=False)
        if not info:
            return False, "Instagram: пустой ответ. Нужен вход в аккаунт."
        return True, ""
    except yt_dlp.utils.ExtractorError as e:
        msg = str(e)
        if any(x in msg.lower() for x in [
            'login', 'logged', 'private', 'login required', 'please log in',
            '403', 'not available without login'
        ]):
            return False, "Instagram: требуется вход (cookies)."
        return False, f"Instagram extractor: {msg}"
    except Exception as e:
        return False, f"Instagram probe error: {e}"
# ----------------------------------------------------------------------------------------------------




@bot.message_handler(func=lambda sms: True)
def installers(sms):
    user_id = sms.from_user.id
    link = (sms.text or '').strip()

    try:
        if 'instagram.com/reel' in link:
                filename = f'instagram_reel_{user_id}.mp4'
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
                        if os.path.getsize(filename) > 50 * 1024 * 1024:
                            bot.send_message(user_id, "❌ Файл слишком большой для отправки!", timeout=120)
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





# ----------------------------------------FULL ERROR FIX CODE ----------------------------------------
        elif 'instagram.com/p/' in link:
            link = ig_clean_url(link)
            ydl_opts = build_ig_ydl_opts(f'ig_{user_id}_%(id)s.%(ext)s')
            ydl_opts.update({
                'format': 'best[ext=jpg]/best[ext=png]/best[ext=mp4]/bestvideo*+bestaudio/best',
            })
            ok, why = ig_login_probe(link, ydl_opts)
            if not ok:
                bot.send_message(user_id, f"❌ {why} Для постов/каруселей нужен рабочий cookies.txt (sessionid) или доступ к куки из браузера.", parse_mode='HTML')
                return

            files = []
            desc = ""
            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(link, download=True)
                desc = info.get('description') or info.get('title') or ''
                files = collect_downloaded(info, fallback_glob=f'ig_{user_id}_*.*')
                if not files:
                    raise Exception("No media found in yt_dlp response")

                batches, opened = make_album_media(files)
                sent_any = False
                for b in batches:
                    if b:
                        bot.send_media_group(user_id, b, timeout=120)
                        sent_any = True
                close_opened(opened)
                cleanup(glob.glob(f'ig_{user_id}_*.*'))

                if sent_any:
                    send_description(bot, user_id, desc)
                else:
                    bot.send_message(user_id, "❌ Instagram: файлы слишком большие или неподдерживаемые.", parse_mode='HTML')
            except Exception as e:
                print(f"yt_dlp failed for Instagram post: {str(e)}. Falling back to Playwright.")
                try:
                    from playwright.sync_api import sync_playwright
                    with sync_playwright() as p:
                        browser = p.chromium.launch(headless=True)
                        context = browser.new_context(user_agent=UA)
                        if os.path.exists('cookies.txt'):
                            with open('cookies.txt', 'r') as f:
                                cookies = [line.strip().split('\t') for line in f if line.strip() and not line.startswith('#')]
                                cookies = [{'name': c[5], 'value': c[6], 'domain': c[0], 'path': c[2]} for c in cookies if len(c) >= 7]
                                context.add_cookies(cookies)
                        page = context.new_page()
                        page.goto(link, timeout=60000)
                        page.wait_for_load_state('networkidle')
                        media_elements = page.query_selector_all('div[role="button"] img[src*="instagram.com"], video source')
                        desc = (page.query_selector('meta[name="description"]').get_attribute('content') if page.query_selector('meta[name="description"]') else '')
                        local_paths = []
                        for idx, elem in enumerate(media_elements[:20]):  # Limit to 20 media files
                            media_url = elem.get_attribute('src')
                            if not media_url:
                                continue
                            ext = 'jpg' if elem.tag_name == 'img' else 'mp4'
                            media_filename = f'ig_media_{user_id}_{idx}.{ext}'
                            media_response = requests_get_with_retry(
                                media_url,
                                headers={'User-Agent': UA, 'Referer': 'https://www.instagram.com/'},
                                timeout=15
                            )
                            if media_response and media_response.status_code == 200:
                                with open(media_filename, 'wb') as f:
                                    f.write(media_response.content)
                                if within_limit(media_filename):
                                    local_paths.append(media_filename)
                        browser.close()

                        if local_paths:
                            batches, opened = make_album_media(local_paths)
                            sent_any = False
                            for b in batches:
                                if b:
                                    bot.send_media_group(user_id, b, timeout=120)
                                    sent_any = True
                            close_opened(opened)
                            cleanup(local_paths)
                            if sent_any:
                                send_description(bot, user_id, desc)
                            else:
                                bot.send_message(user_id, "❌ Instagram: файлы слишком большие или неподдерживаемые.", parse_mode='HTML')
                        else:
                            bot.send_message(user_id, "❌ Instagram: медиа не найдено. Проверьте ссылку или куки.", parse_mode='HTML')
                except Exception as e2:
                    bot.send_message(user_id, f"❌ Instagram ошибка загрузки: {safe(str(e))}", parse_mode='HTML')
                cleanup(glob.glob(f'ig_{user_id}_*.*'))
                cleanup(glob.glob(f'ig_media_{user_id}_*.*'))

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
                if os.path.exists('cookies.txt'):
                    ydl_opts['cookiefile'] = 'cookies.txt'
                try:
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        info = ydl.extract_info(clean, download=True)
                    desc_txt = info.get('title') or info.get('description') or ''
                    files = collect_downloaded(info, fallback_glob=f'tt_{user_id}_*.*')
                    if files:
                        batches, opened = make_album_media(files)
                        for b in batches:
                            if b:
                                bot.send_media_group(user_id, b, timeout=120)
                                sent_any = True
                        close_opened(opened)
                        send_description(bot, user_id, desc_txt)
                    cleanup(glob.glob(f'tt_{user_id}_*.*'))
                except Exception as e:
                    print(f"yt_dlp failed for TikTok video: {str(e)}. Trying photo fallback.")

            if sent_any:
                return

            r = requests_get_with_retry(clean, headers, timeout=20)
            if not r:
                bot.send_message(user_id, "❌ TikTok: не удалось открыть ссылку.", parse_mode='HTML')
                return

            m_desc = re.search(r'<meta name="description" content="(.*?)">', r.text)
            desc_txt = m_desc.group(1) if m_desc else ''

            img_urls = tiktok_extract_photo_images(r.text)
            if not img_urls:
                try:
                    with sync_playwright() as p:
                        browser = p.chromium.launch(headless=True)
                        context = browser.new_context(user_agent=UA)
                        if os.path.exists('cookies.txt'):
                            with open('cookies.txt', 'r') as f:
                                cookies = [line.strip().split('\t') for line in f if line.strip() and not line.startswith('#')]
                                cookies = [{'name': c[5], 'value': c[6], 'domain': c[0], 'path': c[2]} for c in cookies if len(c) >= 7]
                                context.add_cookies(cookies)
                        page = context.new_page()
                        page.goto(clean, timeout=60000)
                        page.wait_for_load_state('networkidle')
                        images = page.query_selector_all('div[class*="image-card"] img[src*="tiktokcdn.com"]')
                        img_urls = [img.get_attribute('src') for img in images if img.get_attribute('src')]
                        desc_txt = (page.query_selector('meta[name="description"]').get_attribute('content') if page.query_selector('meta[name="description"]') else '')
                        browser.close()
                except Exception as e:
                    print(f"Playwright failed for TikTok: {str(e)}")

            if not img_urls:
                bot.send_message(user_id, "❌ TikTok: не удалось извлечь медиа (видео/фото). Проверьте ссылку или куки.", parse_mode='HTML')
                return

            local_paths = []
            for i, u in enumerate(img_urls[:20]):  
                ir = requests_get_with_retry(u, headers, timeout=20)
                if not ir or ir.status_code != 200:
                    continue
                ctype = ir.headers.get('Content-Type', '')
                ext = '.jpg' if 'jpeg' in ctype else ('.png' if 'png' in ctype else '.webp')
                path = f'tt_img_{user_id}_{i}{ext}'
                with open(path, 'wb') as f:
                    f.write(ir.content)
                if within_limit(path):
                    local_paths.append(path)
                else:
                    os.remove(path)

            batches, opened = make_album_media(local_paths)
            sent = False
            for b in batches:
                if b:
                    bot.send_media_group(user_id, b, timeout=120)
                    sent = True
            close_opened(opened)
            cleanup(local_paths)

            if sent:
                send_description(bot, user_id, desc_txt)
            else:
                bot.send_message(user_id, "❌ TikTok: не удалось отправить изображения.", parse_mode='HTML')
# ----------------------------------------------------------------------------------------------------

       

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



bot_commands()
bot.polling(none_stop=True)