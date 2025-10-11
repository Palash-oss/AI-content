import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'

const MarkdownRenderer = ({ content }) => {
  return (
    <div className="prose prose-primary max-w-none">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          h1: ({node, ...props}) => <h1 className="text-3xl font-bold text-primary-900 mb-4 mt-8" {...props} />,
          h2: ({node, ...props}) => <h2 className="text-2xl font-semibold text-primary-900 mb-3 mt-6" {...props} />,
          h3: ({node, ...props}) => <h3 className="text-xl font-semibold text-primary-900 mb-2 mt-4" {...props} />,
          p: ({node, ...props}) => <p className="text-primary-700 mb-4 leading-relaxed" {...props} />,
          ul: ({node, ...props}) => <ul className="list-disc list-inside mb-4 space-y-2 text-primary-700" {...props} />,
          ol: ({node, ...props}) => <ol className="list-decimal list-inside mb-4 space-y-2 text-primary-700" {...props} />,
          li: ({node, ...props}) => <li className="text-primary-700" {...props} />,
          strong: ({node, ...props}) => <strong className="font-semibold text-primary-900" {...props} />,
          em: ({node, ...props}) => <em className="italic" {...props} />,
          code: ({node, inline, ...props}) => 
            inline ? 
              <code className="px-2 py-1 bg-primary-50 text-primary-900 rounded text-sm font-mono" {...props} /> :
              <code className="block p-4 bg-primary-900 text-white rounded-lg overflow-x-auto text-sm font-mono my-4" {...props} />,
          blockquote: ({node, ...props}) => <blockquote className="border-l-4 border-primary-900 pl-4 italic text-primary-600 my-4" {...props} />,
          a: ({node, ...props}) => <a className="text-primary-600 hover:text-primary-900 underline" {...props} />,
          hr: ({node, ...props}) => <hr className="my-8 border-primary-200" {...props} />
        }}
      >
        {content}
      </ReactMarkdown>
    </div>
  )
}

export default MarkdownRenderer