Handy utilty for quickly removing dupe photos.

I recommend:

1. run `by datetaken.py` with `root` set to where you keep your photos. It should bin your photos by the minute taken.
1. b) Other by_x files let you compare photos using the perception hash or hexdigest (for saved photos e.g.)
2. point the backend nodejs server at the output `photos.json` and folder where you keep your photos
3. run the front and backend, and you should be presented with a UI that lets you choose which photos to keep or remove.
4. click what to kill, press enter to submit. Files will be renamed to `{filename}_dupe` which lets you permanently delete them later