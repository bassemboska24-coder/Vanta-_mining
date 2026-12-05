
    ).fetchone()[0]

    await update.message.reply_text(
        f"👥 Your team: {count}\n\n"
        f"🔗 Your referral link:\n{link}\n\n"
        f"🎁 Reward per referral: {REF_REWARD} VNT"
    )


async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    u = user(uid)

    if not u:
        await update.message.reply_text("Use /start first.")
        return

    await update.message.reply_text(
        f"💰 Your balance: {u[1]} VNT"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 VANTA MINING COMMANDS\n\n"
        "/start - Register\n"
        "/mine - Start mining\n"
        "/claim - Collect mining rewards\n"
        "/daily - Daily reward\n"
        "/ref - Referral link\n"
        "/balance - Check balance\n"
        "/help - Help"
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("mine", mine))
    app.add_handler(CommandHandler("claim", claim))
    app.add_handler(CommandHandler("daily", daily))
    app.add_handler(CommandHandler("ref", referral))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("help", help_command))

    print("VANTA MINING BOT IS RUNNING")
    app.run_polling()


if __name__ == "__main__":
    main()
