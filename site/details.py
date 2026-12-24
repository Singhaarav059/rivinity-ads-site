# What every page says after its first scene. One worked example per page, the same figures as brand.py. Sample records.
R = '\u20b9'
BEN = {
 'campaign-posting': ('Everything a campaign needs.', 'Six parts of one form. Fill in what you know, skip what you do not.', [
  ('Four goals', 'Website visits, leads, sales or awareness. Pick one and the form asks only for what it needs.', ('chips', ['Visits', 'Leads', 'Sales', 'Awareness'])),
  ('Start from a template', 'A shop visit, a lead form, an online store or an event, already half written.', ('rows', [('Local shop visits', 'Ready'), ('Event awareness', 'Ready')])),
  ('Talk to the builder', 'Write one sentence. It answers with a draft and asks for what is missing.', ('msg', ['Cafe in Mumbai, \u20b9500 a day', 'Got it. What should people visit?'])),
  ('Budget by the day', 'A daily amount, a start and an end. It never spends past either.', ('rows', [('Each day', R + '3,571'), ('Ends', '26 December')])),
  ('Drafts that wait', 'Stop halfway and come back tomorrow. Nothing is lost and nothing has run.', ('num', ('1', 'draft saved today'))),
  ('A change log', 'Who changed what, and when. Budgets and pauses included.', ('rows', [('Budget raised', '14:20'), ('Pune paused', '09:05')]))]),
 'targeting': ('Narrow it without losing it.', 'Six ways to say who should see the ad.', [
  ('Places', 'Countries, states, cities and PIN codes, mixed as you like.', ('chips', ['India', 'Mumbai', '400052'])),
  ('Age', 'A range, not a guess. Leave it wide when you are not sure.', ('rows', [('From', '18'), ('To', '45')])),
  ('Interests', 'Ten broad subjects, such as food, travel, fashion or finance.', ('chips', ['Food', 'Events', 'Travel'])),
  ('Devices', 'Phones, tablets, desktops, and the system they run on.', ('sw', [('Phones', 1), ('Desktops', 1), ('Tablets', 0)])),
  ('Languages', 'Show the ad to people who can read it.', ('rows', [('English', 'On'), ('Hindi', 'On')])),
  ('Saved audiences', 'Name a mix once and use it in the next campaign.', ('rows', [('Mumbai, evenings', '2 campaigns')]))]),
 'preflight': ('Small checks, large savings.', 'Six details that stop an ad from failing in public.', [
  ('Five previews', 'Native, display, video, push and in-feed, drawn at their real sizes.', ('chips', ['Native', 'Display', 'Video'])),
  ('Two devices', 'The same ad on a phone and on a desktop, one press apart.', ('sw', [('Phone', 1), ('Desktop', 1)])),
  ('Headline length', 'Counts as you type, and warns before the words are cut.', ('bar', ('31 of 50 characters', 62))),
  ('Copy A to B', 'Start the second version from the first and change one thing.', ('msg', ['Copied to variant B', 'Only the headline changed'])),
  ('Four checks', 'Size, format, content policy and landing page, in one press.', ('num', ('7 of 8', 'passed so far'))),
  ('Launch the winner', 'The version you like goes straight into a new campaign.', ('rows', [('Variant A', 'Ready')]))]),
 'campaign-reports': ('More than four numbers.', 'What sits behind the first line of the report.', [
  ('This period, last period', 'Two lines on one chart, so a good week looks like one.', ('sw', [('Compare', 1)])),
  ('By creative', 'The two versions side by side, with the click rate of each.', ('rows', [('Variant A', '0.81%'), ('Variant B', '0.66%')])),
  ('By format', 'Where the clicks came from.', ('rows', [('Native', '281'), ('Display', '151')])),
  ('By goal', 'Visits, leads, sales and awareness, each on its own line.', ('bar', ('Get sales, share of spend', 64))),
  ('Dates you choose', 'Seven days, thirty, or from any day to any other.', ('chips', ['7 days', '30 days', 'Custom'])),
  ('CSV', 'What you see is what you get in the file.', ('num', ('3', 'lines, one press')))]),
 'websites': ('Good neighbours for good ads.', 'Six things that keep a website ready.', [
  ('One tag for ownership', 'A meta tag in the page head. Leave it there and you will never be asked again.', ('rows', [('dailynews.com', 'Found')])),
  ('A subject', 'News, technology, education, entertainment. It helps the right ads find you.', ('chips', ['News', 'Technology', 'Education'])),
  ('Several sites', 'Each with its own slots and its own numbers, under one login.', ('num', ('4', 'websites added'))),
  ('Checked by a person', 'Somebody opens the site before the first ad does.', ('rows', [('finstack.co', 'In review')])),
  ('A reason, always', 'If a site is sent back, you are told what to change.', ('msg', ['Two pages are empty', 'Fixed, sent again'])),
  ('Pause without losing', 'Turn a site off for a week. The history stays.', ('sw', [('metropulse.net', 1), ('Old blog', 0)]))]),
 'placements': ('Everything a slot can do.', 'Eight details, all set from the publisher console.', [
  ('Five formats', 'Banner, native, popunder, push and social bar. One slot, one format.', ('chips', ['Banner', 'Native', 'Popunder', 'Push', 'Social bar'])),
  ('An ID of its own', 'Every slot has a placement ID, so you always know which one earned.', ('rows', [('Header', 'pl-2041'), ('Feed', 'pl-2042')])),
  ('One line of code', 'Async, so your page appears first and the ad follows.', ('msg', ['script async tag.js', 'Copied'])),
  ('Room is kept', 'The slot holds its size, so the text does not jump.', ('bar', ('Height kept for the ad', 100))),
  ('Test before live', 'See a sample ad in the slot before a real one comes.', ('sw', [('Sample ad', 1)])),
  ('Pause one', 'Turn a slot off and the others carry on.', ('sw', [('Header', 1), ('Side column', 0)])),
  ('Clearly an ad', 'The word Sponsored is part of the unit.', ('rows', [('Label', 'Sponsored')])),
  ('Numbers for each', 'Impressions, clicks and earnings, slot by slot.', ('num', ('1.77%', 'click rate in the feed')))]),
 'earnings': ('Money you can follow.', 'Six details that answer the usual questions.', [
  ('Two ways to be paid', 'UPI or bank transfer. Save it once, change it when you like.', ('sw', [('UPI', 1), ('Bank transfer', 0)])),
  ('By website', 'Several sites, one balance, each one listed.', ('rows', [('dailynews.com', R + '1,245.50')])),
  ('By day', 'A quiet Sunday and a busy Monday, side by side.', ('bar', ('Best day this month, Monday', 88))),
  ('Per thousand', 'What a thousand impressions paid, for each slot.', ('rows', [('Social bar', R + '108.00'), ('Feed', R + '82.89')])),
  ('Payout history', 'Date, method, amount and status for each payout.', ('num', ('6 days', 'to the next one'))),
  ('A person to ask', 'A payout question opens a ticket with the rows beside it.', ('msg', ['Why is Tuesday lower?', 'The header was paused until noon']))]),
 'live-delivery': ('For the hours nobody is watching.', 'Most slots fill themselves. These rules look after the rest.', [
  ('Fits, or does not show', 'A 300 x 250 slot never receives a 728 x 90 ad.', ('rows', [('Slot', '300 x 250'), ('Ad', '300 x 250')])),
  ('Even through the day', 'The budget is spread, so it is not gone by ten in the morning.', ('bar', ('Spent by noon', 50))),
  ('Three regions', 'North America, Europe and APAC, each with its own forecast.', ('chips', ['North America', 'Europe', 'APAC'])),
  ('Paused is paused', 'Stop a campaign and the next slot already knows.', ('sw', [('Store opening', 1), ('Pune only', 0)])),
  ('No fit, no ad', 'If nothing suits the page, the slot stays quiet.', ('msg', ['No video for finstack.co', 'Slot left empty'])),
  ('A forecast first', 'Daily impressions and a suggested rate, by country.', ('rows', [('India', '12,400 a day'), ('Rate', R + '18.00')])),
  ('Counted for both', 'The same impression appears in both consoles.', ('num', ('58,240', 'on both sides')))]),
 'wallet': ('Made for people who read statements.', 'Six things a wallet should tell you.', [
  ('Four ways in', 'UPI, card and net banking at once. Bank transfer when you prefer paper.', ('chips', ['UPI', 'Card', 'Net banking', 'Bank transfer'])),
  ('Every draw', 'Each day, each campaign, each amount.', ('rows', [('13 December', '- ' + R + '92.56'), ('14 December', '- ' + R + '92.56')])),
  ('What is left', 'The balance is shown against the budgets that will use it.', ('bar', ('Left of ' + R + '50,000', 97))),
  ('Documents', 'Receipts and statements by month, in one list.', ('rows', [('December', '1 receipt'), ('Status', 'Ready')])),
  ('Any amount', 'Three quick amounts, or one of your own.', ('chips', [R + '500', R + '1,000', R + '5,000', 'Other'])),
  ('Fee in plain sight', 'The platform fee is written on each bill, even when it is nothing.', ('rows', [('Platform fee', R + '0.00')]))]),
 'conversions': ('What tracking should not forget.', 'Seven quiet rules behind one number.', [
  ('Any event', 'An order, a sign-up, a booking or a call. You choose the name.', ('chips', ['Order', 'Sign-up', 'Booking'])),
  ('One address', 'The same postback link for every campaign.', ('rows', [('Click ID', 'Filled in'), ('Event', 'order')])),
  ('Counted once', 'The same order sent twice is still one order.', ('num', ('1', 'repeat skipped today'))),
  ('Which ad', 'Each conversion remembers the creative, the slot and the city.', ('rows', [('c-8841', 'Native, Mumbai')])),
  ('How long it took', 'From the tap to the order, in minutes or days.', ('bar', ('Within the first hour', 72))),
  ('Send a test', 'A made-up order shows the link works before real ones arrive.', ('msg', ['Test order sent', 'Received, not counted'])),
  ('Off when not needed', 'It is set for each campaign. Leave it out and nothing is tracked.', ('sw', [('Store opening', 1), ('Brand film', 0)]))]),
 'live-board': ('What the board is good for.', 'One glance in the morning, one before lunch.', [
  ('Who is on air', 'Every slot with the ad it is carrying right now.', ('rows', [('dailynews.com', 'Native'), ('techworld.io', 'Display')])),
  ('What is waiting', 'Sites and campaigns that still need a person.', ('num', ('1', 'site in review'))),
  ('Where it runs', 'Regions, side by side, with their share of the day.', ('bar', ('APAC, share of today', 58))),
  ('What did not fit', 'An empty slot tells you why it is empty.', ('msg', ['finstack.co, video', 'No video ad approved yet'])),
  ('For both sides', 'Publishers see slots. Advertisers see campaigns. It is the same board.', ('sw', [('As a publisher', 1), ('As an advertiser', 0)])),
  ('From board to report', 'Press a line and its report opens.', ('chips', ['By slot', 'By format', 'By region']))]),
 'about': ('What we hold on to.', 'Six habits that shape the exchange.', [
  ('Test before spend', 'An ad is looked at four ways before it costs a rupee.', ('num', ('4', 'checks on every variant'))),
  ('A person reads it', 'Every campaign and every website is opened by somebody first.', ('rows', [('Target', 'Under 15 minutes')])),
  ('One truth', 'Both sides see the same impression, counted once.', ('sw', [('Advertiser', 1), ('Publisher', 1)])),
  ('Nothing to replace', 'One tag and one link beside what you already use.', ('chips', ['One tag', 'One link'])),
  ('Say what it costs', 'Budget, spend and fee are always on the same page.', ('rows', [('Platform fee', R + '0.00')])),
  ('Answer the ticket', 'You write to support and the founder is close by.', ('msg', ['Can I pause one city?', 'Yes. I have opened the page for you']))]),
}

STP = {
 'placements': ('From an empty corner to a paid one.', 'Four steps in the publisher console.', [
  ('Choose the website', 'Only sites that are verified and approved are in the list.', 'New placement', [('Website', 'dailynews.com'), ('Status', 'Approved'), ('Pages', '21'), ('Slots so far', '2')], 'Add another site any time.'),
  ('Name the slot', 'Call it what your team calls it. The format decides the size.', 'New placement', [('Name', 'In the feed'), ('Format', 'Native'), ('Size', '1.91:1'), ('Shown on', 'Phone and desktop')], 'One slot carries one format.'),
  ('Paste the tag', 'Put the line where the ad should appear. It works in any page you can edit.', 'Ad code', [('Script', 'Async'), ('Placement ID', 'pl-2042'), ('Copied', 'Yes'), ('Goes in', 'The page body')], 'The page loads first, then the ad.'),
  ('Watch it fill', 'A sample ad shows it works. Then approved campaigns take over.', 'In the feed', [('Tag', 'Found'), ('Sample ad', 'Shown'), ('First campaign', 'Store opening'), ('Status', 'Serving')], 'Its numbers start the same minute.')]),
 'advertisers': ('Four steps from sign-up to live.', 'The way a first campaign usually goes.', [
  ('Sign up', 'Create an advertiser workspace and fund the wallet by UPI, card or bank transfer.', 'Workspace', [('Name', 'Corner Roast'), ('Role', 'Advertiser'), ('Wallet', R + '50,000'), ('Paid by', 'UPI')], 'Start with ' + R + '500 if you like.'),
  ('Create the campaign', 'Start with the AI builder, a template, or set it up by hand.', 'New campaign', [('Started from', 'One sentence'), ('Goal', 'Get website visits'), ('Formats', 'Native, display'), ('Status', 'Draft')], 'Change anything before it leaves.'),
  ('Set budget and places', 'A daily amount, the cities, and a radius around them.', 'Targeting', [('Cities', 'Delhi, Mumbai'), ('Radius', '25 km'), ('Budget', R + '50,000'), ('Runs for', '14 days')], 'Four checks, then a person reads it.'),
  ('Follow the results', 'Impressions, clicks, CTR and spend, for each city and each creative.', 'Report', [('Impressions', '58,240'), ('Clicks', '432'), ('CTR', '0.74%'), ('Spend', R + '1,295.84')], 'Take the rows with you as CSV.')]),
 'consoles': ('One campaign, seen from all four.', 'The same store opening, as it moves from desk to desk.', [
  ('The advertiser posts it', 'Two cities, two formats, one budget.', 'Advertiser', [('Campaign', 'Store opening'), ('Cities', 'Delhi, Mumbai'), ('Budget', R + '50,000'), ('Status', 'Draft')], '10:02'),
  ('The tester checks it', 'Each variant against its slot, the policy and the landing page.', 'Ad tester', [('Variants', '2'), ('Checks', '8 of 8'), ('Fixed on the way', 'One image'), ('Status', 'Ready')], '10:09'),
  ('The admin reads it', 'The ad, the page and the places, on one screen.', 'Admin', [('Waiting', '12 minutes'), ('Creative', 'Fine'), ('Landing page', 'Opens'), ('Status', 'Approved')], '10:21'),
  ('The publisher shows it', 'It fits the feed slot, so it takes it.', 'Publisher', [('Website', 'dailynews.com'), ('Slot', 'In the feed'), ('Status', 'Serving'), ('Counted for', 'Both sides')], '10:24')]),
}

DAY = {
 'campaign-posting': ('One morning, one campaign.', 'Corner Roast opens in Khar on Friday.', 'plan', [
  ('10:02', 'One sentence', 'New cafe in Mumbai and Delhi, more visits to the page. The builder answers with a draft.'),
  ('10:05', 'Two pictures', 'A native ad and a display box. The headline is shortened by four words.'),
  ('10:09', 'Four checks', 'One image is 20 pixels too wide. It is fixed before anybody else sees it.'),
  ('10:21', 'Approved', 'A person has read it. The first slot fills three minutes later.'),
  ('11:19', 'A visit', 'Somebody taps, looks at the map and walks in. It is counted.')]),
 'live-board': ('A day on the exchange.', 'The same board at five different hours.', 'plan', [
  ('06:00', 'The first readers', 'Phones wake up before desktops. News sites fill first.'),
  ('09:30', 'The review desk', 'Three campaigns are waiting. The oldest has been there for nine minutes.'),
  ('12:00', 'Half the day', 'Budgets that are spread evenly are half spent.'),
  ('18:40', 'Evening', 'Food and event ads were set for this hour. They take over.'),
  ('23:59', 'The count', 'Both consoles close the day on the same number.')]),
}

# (who, device, title, rows, button, note)
TRI = {
 'preflight': ('One ad, three screens.', 'The same creative, looked at the way people will meet it.', [
  ('On a phone', 'phone', 'dailynews.com', [('Slot', 'In the feed')], 'Shop now', 'Where most readers see it.'),
  ('On a desktop', 'desk', 'Variant A and variant B', [('Slot', 'Beside the story')], 'Launch variant A', 'Two versions, side by side.'),
  ('In your hand', 'hand', 'Four checks', [('Size', 'Passed')], 'Test again', 'What still has to change.')]),
 'campaign-review': ('Everybody sees the same status.', 'Store opening, nine minutes after it was sent.', [
  ('The advertiser', 'phone', 'In review', [('Sent', '10:09')], 'See the campaign', 'No need to write and ask.'),
  ('The reviewer', 'hand', 'Store opening', [('Creative', 'Reading')], 'Approve', 'Everything on one page.'),
  ('The desk', 'desk', 'Review queue', [('Waiting', '3')], 'Open the oldest', 'The oldest is always on top.')]),
 'publishers': ('One ad, three people.', 'What each of them sees when the feed slot fills.', [
  ('The reader', 'phone', 'dailynews.com', [('Slot', 'In the feed')], 'Read on', 'The story first, the ad beside it.'),
  ('You', 'desk', 'Your slots today', [('Slots', '3')], 'Open the feed slot', 'You choose where ads may stand.'),
  ('The advertiser', 'hand', 'Store opening', [('Shown on', 'dailynews.com')], 'See the report', 'The same impression, counted once.')]),
}

RUL = {
 'campaign-reports': ('Move the number, see the price.', 'This is the sum behind your bill, in the open.', [('The rate', 'What a thousand impressions cost in this campaign.'), ('Only when shown', 'An ad that is not shown is not paid for.'), ('Per city', 'Delhi and Mumbai add up to the same total.'), ('Against the budget', 'Spend always stands next to what you set.')]),
 'campaign-review': ('A wait you can see.', 'The answer comes in order, and you know your place.', [('Oldest first', 'Nobody is moved to the front.'), ('All in one page', 'The reviewer does not have to look for anything.'), ('A target', 'Under fifteen minutes. On busy days it can take longer.'), ('A reason', 'If it comes back, it says what to change.')]),
 'placements': ('How many slots is enough?', 'More slots show more ads. Readers notice too.', [('Start with one', 'The feed or the top of the story. See what it does.'), ('Different formats', 'A banner and a native ad do not compete.'), ('Leave some air', 'A page that is mostly ads is a page people leave.'), ('Look after a week', 'Keep the slots that earn, pause the ones that do not.')]),
 'statistics': ('What a click rate means.', 'The same views, more or fewer clicks.', [('A clue, not a verdict', 'A banner is seen more than it is tapped.'), ('Compare like with like', 'Feed against feed, header against header.'), ('Watch the change', 'A slot that drops for a week needs a look.'), ('Then the earnings', 'The best rate is not always the best slot.')]),
 'live-delivery': ('Spend it across the day.', 'Move the clock and see where the budget should be.', [('From midnight', 'The day\u2019s budget starts again.'), ('Even by default', 'Each hour gets its share.'), ('Hours you choose', 'Only evenings? Then the evening gets all of it.'), ('Never past the line', 'When the day\u2019s budget is spent, the ad rests.')]),
 'conversions': ('What did each one cost?', 'The spend stays the same. More orders make each one cheaper.', [('The spend', R + '1,295.84 over two weeks.'), ('The clicks', '432 people came to the page.'), ('The orders', 'Eighteen of them bought something.'), ('What to change', 'The page, before the budget.')]),
 'targeting': ('Choose the hours, not only the place.', 'The same daily budget, held for the hours that matter.', [('Evenings first', 'Hours are added from the busiest one outwards.'), ('By day of the week', 'A lunch offer does not need Sundays.'), ('Local time', 'Each city runs on its own clock.'), ('Leave it open', 'All day is a good place to start.')]),
}

LAY = {
 'campaign-reports': ('Three ways to read one campaign.', 'The same 58,240 impressions, sorted differently.', [
  ('By city', 'Store opening', [('Delhi, views', '31,400'), ('Delhi, spend', R + '698.65'), ('Mumbai, views', '26,840'), ('Mumbai, spend', R + '597.19')], 'Total ' + R + '1,295.84'),
  ('By format', 'Store opening', [('Native, clicks', '281'), ('Display, clicks', '151'), ('Together', '432'), ('CTR', '0.74%')], 'Native brings two in three'),
  ('By result', 'Store opening', [('Conversions', '18'), ('Rate', '4.17%'), ('Cost each', R + '72.00'), ('Left in wallet', R + '48,704.16')], 'Two weeks, two cities')]),
 'ad-formats': ('What to prepare for each.', 'Three papers for the person who makes the pictures.', [
  ('Native', 'In the feed', [('Picture', '1.91:1'), ('Headline', 'Up to 50 letters'), ('Text', 'Up to 120 letters'), ('Button', 'Two words')], 'Looks like a story, says Sponsored'),
  ('Display and banner', 'Beside and above', [('Box', '300 x 250'), ('Strip', '728 x 90'), ('Words', 'As few as you can'), ('Logo', 'Always')], 'Measured to the pixel'),
  ('Video and push', 'Moves, or arrives', [('Film', '16:9'), ('Sound', 'Works without it'), ('Push title', 'One short line'), ('Push text', 'One sentence')], 'First three seconds matter')]),
 'contact': ('Have this ready, or nothing at all.', 'It helps us answer the first time.', [
  ('A campaign', 'Advertisers', [('Its number', 'RV-1042'), ('What you expected', 'One line'), ('What happened', 'One line'), ('A picture', 'If you have one')], 'Campaign setup or billing'),
  ('A website', 'Publishers', [('The address', 'dailynews.com'), ('The slot', 'pl-2042'), ('The page', 'A link'), ('Since when', 'A day is enough')], 'Verification, slots or payouts'),
  ('Something else', 'Everyone', [('Your account', 'The email you use'), ('Your question', 'In your own words'), ('How urgent', 'Be honest')], 'We read all of it')]),
}

CMP = {
 'preflight': ('The same ad, a week apart.', 'What goes wrong live, and what is caught at the desk.', 'Without a test', 'With pre-flight', [('The logo is cut off', 'Image is 20 px too wide'), ('Clicks lead to an error', 'Landing page does not open'), ('Sent back on Friday', 'One word to change'), ('Nobody read past line one', 'Headline is too long'), (R + '8,000 already spent', R + '0 spent')]),
 'statistics': ('From a guess to a number.', 'Two ways to decide what to do with the header.', 'What we thought', 'What it says', [('The header is the best spot', 'The feed earns more'), ('Nobody taps a banner', '58 people did'), ('More views, more money', 'Fewer views, better rate'), ('Sundays are dead', 'Sundays are second'), ('Let us move everything', 'Move one, look again')]),
}

DEV = {
 'campaign-posting': [('Four numbers', 'What is running, what is in review, what it may spend today and what is still a draft.'), ('The campaign', 'Each creative with its own state. One is still being checked.'), ('The list', 'Every campaign with its format, impressions and spend.'), ('The menu', 'From campaigns down to a single ad, without losing your place.')],
 'targeting': [('Four numbers', 'Places, radius, interests and devices, in one line.'), ('The place', 'Khar, with 25 km drawn around it.'), ('The list', 'Every place in the campaign with its own impressions.')],
 'preflight': [('Four numbers', 'Variants, checks passed, what is left to fix and whether the page opens.'), ('The creatives', 'Six units, each tested at its own size.'), ('The list', 'One line for each variant. Amber means it needs you.'), ('The menu', 'Edit, preview and check, in the order you will use them.')],
 'websites': [('Four numbers', 'Added, approved, waiting and tagged.'), ('The pages', 'Nine of twenty-one carry the tag, and which nine.'), ('The list', 'Every site with its subject and its status.')],
 'earnings': [('Four numbers', 'What is ready, what this month made, when it is paid and the rate.'), ('The split', 'One month, three slots. You see which one did the work.'), ('The list', 'Website, slot, impressions and rate, down to the paisa.'), ('The menu', 'Payments, methods and statements are one press away.')],
 'campaign-review': [('Four numbers', 'Waiting, approved today, sent back, and the target.'), ('The clock', 'How long this one has left before it passes the target.'), ('The queue', 'Oldest first, with the checks already done.'), ('The menu', 'Campaigns and websites are read at the same desk.')],
 'live-delivery': [('Four numbers', 'Open slots, filled slots, regions, and the one without an ad.'), ('The match', 'Why Store opening won: the city, the size and the pace.'), ('The list', 'Every slot with the campaign it carries.'), ('The amber line', 'A video slot on a site that is still in review.')],
 'wallet': [('Four numbers', 'What is there, what came in, what went out, and the fee.'), ('The slider', 'Try an amount and see about how many impressions it pays for.'), ('The list', 'Every movement with its date and its campaign.'), ('The menu', 'Documents and payment methods live here too.')],
}

WIR = {
 'campaign-posting': ('One campaign, four desks.', 'What you write once is used everywhere.', 'Store opening', [('targeting', 'Takes the cities and the radius from the brief.'), ('preflight', 'Takes both creatives and sends back what to fix.'), ('campaign-review', 'Reads the ad, the page and the checks.'), ('campaign-reports', 'Fills up from the first impression.')]),
 'placements': ('One slot, four connections.', 'Follow the feed slot on dailynews.com.', 'Slot pl-2042', [('websites', 'Says the site is yours and approved.'), ('live-delivery', 'Finds the ad that fits, each time the page opens.'), ('statistics', 'Counts the views and the clicks.'), ('earnings', 'Turns them into rupees.')]),
 'live-delivery': ('Everything meets here.', 'Campaigns come in on the left. Slots are on the right.', 'One open slot', [('campaign-posting', 'Brings the approved campaigns and their budgets.'), ('targeting', 'Says where and when each one may show.'), ('placements', 'Brings the open slots, with size and format.'), ('conversions', 'Hears what happened after the tap.')]),
}

QH = {
 'campaign-posting': ('Before the first campaign.', 'Five things people ask us at the start.'), 'targeting': ('Is it close enough?', 'About places, people and maps.'), 'preflight': ('What exactly is tested?', 'Tap the one you wonder about.'), 'campaign-reports': ('About the numbers.', 'Five questions from people who add them up.'),
 'websites': ('Is my site right for this?', 'Asked by writers, editors and one gardener.'), 'placements': ('Before you paste the tag.', 'Five short answers for whoever runs the site.'), 'statistics': ('Reading the table.', 'What the columns say, and what they do not.'), 'earnings': ('Ask like a publisher would.', 'These come up before the first payout.'),
 'campaign-review': ('What are they looking for?', 'Fair. Tap the one you mean.'), 'live-delivery': ('When a slot behaves oddly.', 'Straight answers, nothing to open.'), 'wallet': ('What accountants ask.', 'About money in, money out and the paper between.'), 'conversions': ('Did it really work?', 'Questions from people who paid for clicks before.'),
 'tools': ('Which one first?', 'Five short answers before you choose.'), 'advertisers': ('Before you spend anything.', 'The questions that come before the budget.'), 'publishers': ('Before you add your site.', 'Five answers, one card each.'), 'ad-formats': ('Which one should I use?', 'What others asked about formats.'), 'consoles': ('Whose console is it?', 'Who sees what, and who does not.'), 'features': ('About the parts.', 'What a part does, and what it leaves alone.'), 'live-board': ('Is this really live?', 'Fair question. Tap it.'), 'connects': ('On top means on top.', 'Five answers without small print.'), 'about': ('Good to know about us.', 'Who you will meet and what we are building.')}
QA7 = {
 'campaign-posting': [('How little can I spend?', 'You can add ' + R + '500 to the wallet and set your own daily amount. The campaign stops at the end date or the budget, whichever is first.'), ('Do I need a designer?', 'No. A clear photo, a short headline and one sentence are enough. The preview shows how it will look.'), ('Can I change it after it starts?', 'Yes. Budget, places and dates at any time. A new picture or text is read again before it shows.'), ('What does the AI builder know?', 'Only what you write to it. It asks for what is missing and you check the draft before it goes anywhere.'), ('Can I run several at once?', 'Yes. They share one wallet, and each has its own report.')],
 'targeting': [('How small can an area be?', 'One PIN code, or a radius of 1 km around a point.'), ('Can I leave a place out?', 'Yes. Add the city, then exclude the part you do not serve.'), ('Can I choose by age and interest?', 'Yes. An age range, gender and ten broad interests, next to the places you picked.'), ('Can I target outside India?', 'Yes. What is available depends on the market you pick.'), ('What if the audience is too small?', 'The estimate drops as you narrow it, so you see it before you launch.')],
 'preflight': [('Which formats can I preview?', 'Native, display, video, push and in-feed, on a phone and on a desktop.'), ('What are the four checks?', 'The size against the slot, the format, the words against the content policy, and whether the landing page opens.'), ('Does passing mean approved?', 'Not yet. A person still reads the campaign. Passing first makes that quicker.'), ('How is A compared with B?', 'Before launch you compare how they look and what they pass. After launch, the report shows the click rate of each.'), ('Does a test cost anything?', 'No. Nothing is shown to readers and nothing leaves the wallet.')],
 'campaign-reports': [('How fresh are they?', 'They fill as the campaign delivers. The day is closed at midnight.'), ('What is CPM?', 'What a thousand impressions cost. In this example it is ' + R + '22.25.'), ('Can a client see them?', 'Export the rows as CSV and send the file. No login needed.'), ('Why do two tools disagree?', 'We count when the ad is shown. A website counts when its page has loaded. A small gap is normal.'), ('How far back can I look?', 'Pick any dates since the campaign began.')],
 'websites': [('How big must it be?', 'There is no size written in stone. A site with real pages and real readers is a good start.'), ('Which subjects are allowed?', 'News, technology, education, entertainment and more. The reviewer looks at the content policy.'), ('Can I add a blog on a free host?', 'If you can put a tag in the page head, you can verify it.'), ('How long does it take?', 'The check is quick when the tag is found. The reading depends on the queue.'), ('Can I add several?', 'Yes, all under one login.')],
 'placements': [('Will the tag slow my page?', 'It loads on its own, after your page has started. Your text does not wait for it.'), ('Where should the first one go?', 'Inside the feed or after the first paragraphs. That is where people are reading.'), ('Can I choose what shows?', 'You choose the format and the place. Every ad has been read by a person before it reaches you.'), ('What if no ad fits?', 'The slot stays empty and quiet.'), ('Can I use my own ads too?', 'Yes. Keep your own spaces. The tag only fills the slot it stands in.')],
 'statistics': [('What is a good CTR?', 'It depends on the format. Compare a slot with itself last week first.'), ('Why do views and visits differ?', 'One visit can open several pages, and one page can hold several slots.'), ('Are my own visits counted?', 'Please do not tap your own ads. Odd patterns are looked at by a person.'), ('Can I see one page only?', 'You see one placement. Give a page its own placement to follow it.'), ('Can I export it?', 'Yes. The report has the same rows as a CSV.')],
 'earnings': [('When am I paid?', 'The console shows the next payout date beside your balance.'), ('How am I paid?', 'By UPI or bank transfer. You save the method once.'), ('Why did a day drop?', 'Open the day. Usually a slot was paused or a campaign ended.'), ('Do all formats pay the same?', 'No. In this example the social bar earns most for a thousand, and the feed earns most in total.'), ('Is a fee taken off?', 'The platform fee shown today is ' + R + '0.00. Your payment provider may have its own charges.')],
 'campaign-review': [('Who reads my campaign?', 'A person with the admin role, with your four checks already on the page.'), ('What do they look at?', 'The picture, the words, the landing page and whether the places make sense.'), ('Why was mine sent back?', 'The reason is written on the campaign. Change it and send it again.'), ('Is it always fifteen minutes?', 'That is the target. Actual times may vary.'), ('Are websites read too?', 'Yes. The same desk opens every site before it carries an ad.')],
 'live-delivery': [('Who decides which ad shows?', 'The place, the size, the format and the device have to agree. Then the pace of each budget.'), ('Can one ad take every slot?', 'No. It only takes what fits, and its daily budget is spread.'), ('Why is a slot empty?', 'Nothing approved fits it right now. It asks again the next time the page opens.'), ('Can I see where mine ran?', 'Yes. The report lists the city and the format.'), ('How soon does a pause work?', 'From the next slot on.')],
 'wallet': [('When does the money leave?', 'Only when an ad is shown. A campaign that waits costs nothing.'), ('Which payments work?', 'UPI, card, net banking and bank transfer. A transfer takes a little longer to arrive.'), ('What happens at zero?', 'Campaigns rest until you add funds. Nothing goes below zero.'), ('Is there a platform fee?', 'It is shown as ' + R + '0.00 on campaigns today. Your bank or card may charge its own.'), ('Where are my receipts?', 'Under Documents, by month.')],
 'conversions': [('Do I need a developer?', 'Your shop has to call one address after an order. Most shop systems have a field for it.'), ('What is a click ID?', 'A short code added to the link. It comes back with the order, so we know which ad it was.'), ('Is it on for every campaign?', 'No. You set it up for each campaign that needs it.'), ('What about people\u2019s details?', 'The link carries the click ID and the event. No name, no address.'), ('What if an order is sent twice?', 'It is counted once.')],
 'tools': [('Do I need all twelve?', 'No. Advertisers use four, publishers use four, and the rest work in the background.'), ('Is it one account?', 'You choose a role when you sign up. Each role opens its own console.'), ('Where do I start?', 'With an ad: campaign posting. With a website: websites.'), ('Can I look first?', 'Yes. The consoles open with sample records inside.'), ('Does it work on a phone?', 'Yes. Every console has a phone layout.')],
 'advertisers': [('What do I need to begin?', 'Something to say, a page to send people to, and ' + R + '500 in the wallet.'), ('Which format is best?', 'Start with native and display. Add video when you have one.'), ('What if nobody clicks?', 'Look at the city and the creative first. Then test a second headline.'), ('Can an agency run it for me?', 'Yes. Several campaigns share one wallet and each has its own report.'), ('Can I stop at any time?', 'Yes. Pause it and the rest of the money stays in the wallet.')],
 'publishers': [('What will I earn?', 'It depends on your readers, your slots and the season. The statistics show it from the first day.'), ('Do I give up control?', 'No. You choose the pages, the formats and the number of slots.'), ('What kind of ads will I see?', 'Campaigns that a person has read, for shops, apps, events and services.'), ('Is it hard to add?', 'One tag to prove the site is yours, one line for each slot.'), ('Can I leave?', 'Take the tag out. That is all.')],
 'ad-formats': [('Can one campaign use several?', 'Yes. Each format gets its own creative and its own check.'), ('Which works on phones?', 'All of them. Push, native and the social bar were made for it.'), ('Do I need every size?', 'No. A 300 x 250 box and a 1.91:1 picture cover most pages.'), ('Are popunders annoying?', 'They can be. They open behind the window, and publishers choose whether to allow them.'), ('Can I bring my own HTML?', 'Pictures, text and video for now.')],
 'consoles': [('Can I have two roles?', 'Use one account for each role. The consoles stay separate.'), ('Can my team join?', 'Yes. Add people in settings, each with their own login.'), ('Who sees my campaigns?', 'You, and the reviewer who reads them.'), ('Is the data real?', 'The demo consoles hold sample records, so you can press everything.'), ('Is there a phone version?', 'Yes, the same screens, folded for a phone.')],
 'features': [('Are these add-ons?', 'No. They are all part of the exchange and read the same records.'), ('Do I pay for each?', 'No. You pay for impressions, from the wallet.'), ('Can I ignore some?', 'Of course. Conversion tracking, for example, is optional for each campaign.'), ('What if a part is missing?', 'Open a ticket and tell us what you were trying to do.'), ('Do they work together?', 'Yes. A failed size check stops the campaign before it can spend.')],
 'live-board': [('Is this real traffic?', 'On this page it is sample data. In the console it shows your own slots and campaigns.'), ('How often does it change?', 'Whenever a slot finds a new ad.'), ('What does Review mean?', 'A person has not opened the site or the campaign yet.'), ('Can I put it on a wall?', 'Open the traffic page on a large screen. People do.'), ('Who can see it?', 'Publishers see their own slots, advertisers their own campaigns, admins everything.')],
 'connects': [('Do I have to move my site?', 'No. It stays with the host and the system you use now.'), ('Will it work with my shop system?', 'If you can paste a script and set one address, yes.'), ('Can I keep my other ad partners?', 'Yes. Our tag only fills the slots you give it.'), ('What if I stop?', 'Remove the tag. Your site is as it was.'), ('Who owns my creatives?', 'You do. We show them where you asked us to.')],
 'about': [('Who runs RivinityADS?', 'Prakhar, the founder, builds it, and is the person you talk to from the first campaign.'), ('How do I reach you?', 'Open a ticket from any console, or start from the contact page.'), ('What stage are you at?', 'Early. The consoles are open to try, with sample records inside.'), ('Do you only work in India?', 'We started here. Campaigns can target other countries where there is inventory.'), ('Can I suggest something?', 'Please do. Many parts began as a ticket.')],
}

# colours of each page: light ground, deep ground, accent
T7 = {'campaign-posting': ('#e5dce6', '#3b2f41', '#76587f'), 'targeting': ('#e3e2dc', '#2e2f2c', '#a4742a'), 'preflight': ('#d7e5e0', '#1f3b37', '#35716a'), 'campaign-reports': ('#ece1cc', '#41321f', '#996a27'), 'websites': ('#dde3da', '#21352b', '#467056'), 'placements': ('#ecdcd3', '#48302a', '#9c5a45'), 'statistics': ('#e2e3cf', '#31361f', '#6d7339'), 'earnings': ('#e9dfc9', '#3d3220', '#96702f'), 'campaign-review': ('#dfe6d3', '#263a2c', '#56763d'), 'live-delivery': ('#dce2e5', '#27353c', '#4d6d7f'), 'wallet': ('#d9e0e4', '#24333e', '#456a80'), 'conversions': ('#eddbcf', '#472d23', '#a65a37'),
 'tools': ('#e4e2d2', '#2f3527', '#6d7339'), 'advertisers': ('#eadbd0', '#463128', '#9c5a45'), 'publishers': ('#e8e0cb', '#3b331f', '#8f6d2c'), 'ad-formats': ('#e9dfc9', '#3d3220', '#96702f'), 'consoles': ('#dee1d6', '#2a362d', '#5b7450'), 'features': ('#dbe3d8', '#1f3329', '#467056'), 'live-board': ('#e6ddcd', '#2b2a24', '#a4742a'), 'connects': ('#ecdcd3', '#48302a', '#9c5a45'), 'about': ('#dde3da', '#26332b', '#56763d'), 'contact': ('#e9dfc9', '#3d3220', '#96702f')}
