import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'

const MarkdownRenderer = ({ content }) => {
  return (
    <div className="markdown-content">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          // Headings
          h1: ({ children }) => (
            <h1 className="text-2xl md:text-3xl font-semibold text-primary-900 mb-6 mt-8 first:mt-0 tracking-tight">
              {children}
            </h1>
          ),
          h2: ({ children }) => (
            <h2 className="text-xl md:text-2xl font-semibold text-primary-900 mb-4 mt-8 tracking-tight">
              {children}
            </h2>
          ),
          h3: ({ children }) => (
            <h3 className="text-lg md:text-xl font-medium text-primary-900 mb-3 mt-6">
              {children}
            </h3>
          ),
          h4: ({ children }) => (
            <h4 className="text-base md:text-lg font-medium text-primary-900 mb-2 mt-4">
              {children}
            </h4>
          ),
          
          // Paragraphs
          p: ({ children }) => (
            <p className="text-primary-700 leading-relaxed mb-5 text-[15px]">
              {children}
            </p>
          ),
          
          // Lists
          ul: ({ children }) => (
            <ul className="space-y-2 mb-6 ml-6">
              {children}
            </ul>
          ),
          ol: ({ children }) => (
            <ol className="space-y-2 mb-6 ml-6 list-decimal">
              {children}
            </ol>
          ),
          li: ({ children, ordered }) => (
            <li className="text-primary-700 leading-relaxed text-[15px] pl-2">
              {!ordered && <span className="inline-block w-1.5 h-1.5 rounded-full bg-primary-900 mr-3 -ml-5 align-middle"></span>}
              {children}
            </li>
          ),
          
          // Blockquotes
          blockquote: ({ children }) => (
            <blockquote className="border-l-2 border-primary-900 pl-6 py-2 my-6 italic text-primary-600">
              {children}
            </blockquote>
          ),
          
          // Code blocks
          code: ({ node, inline, className, children, ...props }) => {
            return inline ? (
              <code className="px-2 py-0.5 bg-primary-50 text-primary-900 rounded text-sm font-mono" {...props}>
                {children}
              </code>
            ) : (
              <pre className="bg-primary-900 text-white p-6 rounded-lg overflow-x-auto my-6 text-sm leading-relaxed">
                <code className="font-mono" {...props}>
                  {children}
                </code>
              </pre>
            )
          },
          
          // Links
          a: ({ href, children }) => (
            <a
              href={href}
              className="text-primary-900 underline underline-offset-2 hover:text-primary-700 transition-colors"
              target="_blank"
              rel="noopener noreferrer"
            >
              {children}
            </a>
          ),
          
          // Strong and emphasis
          strong: ({ children }) => (
            <strong className="font-semibold text-primary-900">
              {children}
            </strong>
          ),
          em: ({ children }) => (
            <em className="italic text-primary-800">
              {children}
            </em>
          ),
          
          // Horizontal rule - FIXED
          hr: () => (
            <hr className="border-0 border-t border-primary-200 my-10" />
          ),
          
          // Tables - FIXED
          table: ({ children }) => (
            <div className="overflow-x-auto my-8">
              <table className="min-w-full divide-y divide-primary-200 border border-primary-200 rounded-lg">
                {children}
              </table>
            </div>
          ),
          thead: ({ children }) => (
            <thead className="bg-primary-50">
              {children}
            </thead>
          ),
          tbody: ({ children }) => (
            <tbody className="divide-y divide-primary-100 bg-white">
              {children}
            </tbody>
          ),
          tr: ({ children }) => (
            <tr>
              {children}
            </tr>
          ),
          th: ({ children }) => (
            <th className="px-6 py-4 text-left text-sm font-semibold text-primary-900 whitespace-nowrap">
              {children}
            </th>
          ),
          td: ({ children }) => (
            <td className="px-6 py-4 text-sm text-primary-700 whitespace-pre-wrap">
              {children}
            </td>
          ),
        }}
      >
        {content}
      </ReactMarkdown>
    </div>
  )
}

export default MarkdownRenderer