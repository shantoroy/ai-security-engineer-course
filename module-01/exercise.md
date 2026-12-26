# Exercise: map an app, then add an assistant

From video 1.6. You need a page and a pen, or any drawing tool. Plan on about half an hour.

## Part 1: the app as it is today

Pick a web app you know, like an online shop. Draw:

- [ ] The customer, the website, the database and the payment service
- [ ] Every place untrusted text comes in, such as the search box and the review form
- [ ] A line at every trust boundary

## Part 2: the same app with a chat assistant

Draw it again. This time the assistant:

- reads the reviews
- looks up orders
- can start a refund
- writes logs

Then mark:

- [ ] Each new arrow
- [ ] Every place someone else's text can reach the assistant
- [ ] Every path that ends in money or private data

## Part 3: compare

The new arrows are your new threat surface. For each one:

| New arrow | Whose text can travel along it? | What is the worst result? | Which control, in code, stops it? |
|---|---|---|---|
| Reviews to assistant | | | |
| Assistant to orders | | | |
| Assistant to refunds | | | |
| Assistant to logs | | | |

**Check yourself:** would each control still hold if an attacker fully controlled the model? If not, move it out of the prompt and into code.

Keep both drawings. Later modules come back to them.
